from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import app, db
from models import User, Expense, Budget
import re
from datetime import datetime

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'danger')
            return redirect(url_for('register'))
        
        if not username:
            flash('Please fill out this field', 'danger')
            return redirect(url_for('register'))
        
        email_pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'

        if not re.match(email_pattern, email):
            flash('Invalid email format', 'danger')
            return render_template('register.html')

        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'danger')
            return redirect(url_for('register'))
        
        
        if not password:
            flash('Password is required', 'danger')
            return redirect(url_for('register'))
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful!', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('dashboard'))
        
        flash('Invalid username or password', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    user_expenses = Expense.query.filter_by(user_id=current_user.id).all()
    user_budgets = Budget.query.filter_by(user_id=current_user.id).all()

    # Total expenses
    total_expenses = sum(exp.amount for exp in user_expenses)

    # Group expenses by category
    expenses_by_category = {}
    for exp in user_expenses:
        expenses_by_category.setdefault(exp.category, 0)
        expenses_by_category[exp.category] += exp.amount

    # Recent 5 expenses
    recent_expenses = sorted(user_expenses, key=lambda x: x.date, reverse=True)[:5]

    # Budget usage breakdown
    budgets_data = []
    for budget in user_budgets:
        spent = expenses_by_category.get(budget.category, 0)
        remaining = budget.total_amount - spent
        budgets_data.append({
            "category": budget.category,
            "amount": budget.total_amount,
            "spent": spent,
            "remaining": remaining
        })

    # Total budget (for progress bar)
    total_budget = sum(b.total_amount for b in user_budgets)

    return render_template(
        "dashboard.html",
        total_expenses=total_expenses,
        expenses_by_category=expenses_by_category,
        recent_expenses=recent_expenses,
        budgets_data=budgets_data,
        total_budget=total_budget
    )


@app.route('/add_expense', methods=['POST'])
@login_required
def add_expense():
    amount = request.form.get('expense_amount')
    description = request.form.get('expense_name')
    category = request.form.get('expense_category')
    date_str = request.form.get('expense_date')

    if not amount or not description or not category:
        flash("All fields are required", "danger")
        return redirect(url_for('expenses'))

 # Convert the date string to a Python date object
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        flash("Invalid date format", "danger")
        return redirect(url_for('expenses'))

    new_expense = Expense(
        amount=float(amount),
        description=description,
        category=category,
        date=date,
        user_id=current_user.id
    )
    db.session.add(new_expense)
    db.session.commit()

    # flash("Expense added successfully!", "success")
    return redirect(url_for('expenses'))

@app.route('/delete_expense/<int:expense_id>', methods=['POST'])
@login_required
def delete_expense(expense_id):
    expense = Expense.query.get(expense_id)

    if expense and expense.user_id == current_user.id:
        db.session.delete(expense)
        db.session.commit()
        flash("Expense deleted successfully!", "success")
    else:
        flash("Expense not found or unauthorized", "danger")

    return redirect(url_for('expenses'))

@app.route('/expenses')
@login_required
def expenses():
    user_expenses = Expense.query.filter_by(user_id=current_user.id).all()
    return render_template('expenses.html', expenses=user_expenses, title='Expenses')

@app.route('/budget')
@login_required
def budget():
    user_budgets = Budget.query.filter_by(user_id=current_user.id).all()
    return render_template('budget.html', title='Budgets')

@app.route('/reports')
@login_required
def reports():
    return render_template('reports.html', title='Reports', message='Reports page coming in next sprint')

@app.route('/add_budget', methods=['POST'])
@login_required
def add_budget():
    category = request.form.get('category')
    total_amount = request.form.get('total_amount')

    if not category or not total_amount:
        flash('All fields are required.', 'danger')
        return redirect(url_for('budget'))

    budget = Budget(category=category, total_amount=float(total_amount), user_id=current_user.id)
    db.session.add(budget)
    db.session.commit()
    flash('Budget added successfully!', 'success')
    return redirect(url_for('budget'))

