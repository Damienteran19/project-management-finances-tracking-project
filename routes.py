from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import app, db
from models import User, Expense, Budget
import re
from datetime import datetime
from flask import jsonify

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
    exceeded_budgets = []  # Track budgets that exceed 80%
    for budget in user_budgets:
        spent = expenses_by_category.get(budget.category, 0)
        remaining = budget.total_amount - spent
        percentage = (spent / budget.total_amount) * 100 if budget.total_amount > 0 else 0
        budgets_data.append({
            "category": budget.category,
            "amount": budget.total_amount,
            "spent": spent,
            "remaining": remaining,
            "percentage": percentage
        })
        if percentage >= 80:  # Add to exceeded budgets if 80% or more is spent
            exceeded_budgets.append({
                "category": budget.category,
                "spent": spent,
                "total": budget.total_amount,
                "percentage": percentage
            })

    # Total budget (for progress bar)
    total_budget = sum(b.total_amount for b in user_budgets)

    return render_template(
        "dashboard.html",
        total_expenses=total_expenses,
        expenses_by_category=expenses_by_category,
        recent_expenses=recent_expenses,
        budgets_data=budgets_data,
        total_budget=total_budget,
        exceeded_budgets=exceeded_budgets  # Pass exceeded budgets to the template
    )

@app.route('/add_expenses', methods=['GET', 'POST'])
@login_required
def add_expense():
    if request.method == 'POST':
        data = request.get_json()
        expense = Expense(
            user_id=current_user.id,
            description=data['description'],
            amount=float(data['amount']),
            category=data['category'],
            date=datetime.strptime(data['date'], '%Y-%m-%d')
        )
        db.session.add(expense)
        db.session.commit()
        return jsonify({"success": True, "message": "Expense added successfully"})
    return render_template('expenses.html')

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
    budget = Budget.query.filter_by(user_id=current_user.id).all()
    return render_template('budget.html', title='Budgets', budget=budget)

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

@app.route('/api/expenses')
@login_required
def get_expenses_json():
    user_expenses = Expense.query.filter_by(user_id=current_user.id).all()
    expenses_list = []
    for expense in user_expenses:
        expenses_list.append({
            'id': expense.id,
            'description': expense.description,
            'amount': expense.amount,
            'category': expense.category,
            'date': expense.date.strftime('%Y-%m-%d')
        })
    return jsonify(expenses_list)

@app.route('/budgets/edit/<int:budget_id>', methods=['POST'])
@login_required
def edit_budget(budget_id):
    budget = Budget.query.get_or_404(budget_id)

    if budget.user_id != current_user.id:
        flash("Unauthorized action", "danger")
        return redirect(url_for('budget'))

    category = request.form.get('category')
    total_amount = request.form.get('total_amount')

    if not category or not total_amount:
        flash('All fields are required.', 'danger')
        return redirect(url_for('budget'))

    budget.category = category
    budget.total_amount = float(total_amount)
    db.session.commit()

    flash('Budget updated successfully!', 'success')
    return redirect(url_for('budget'))


@app.route('/budgets/delete/<int:budget_id>', methods=['POST'])
@login_required
def delete_budget(budget_id):
    budget = Budget.query.get_or_404(budget_id)

    if budget.user_id != current_user.id:
        flash("Unauthorized action", "danger")
        return redirect(url_for('budget'))

    db.session.delete(budget)
    db.session.commit()
    flash('Budget deleted successfully!', 'success')
    return redirect(url_for('budget'))


@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/terms')
def terms():
    return render_template('terms.html')


@app.route('/api/reports')
@login_required
def get_reports_data():
    # Get all user expenses
    user_expenses = Expense.query.filter_by(user_id=current_user.id).all()
    
    # Prepare expense data for reports
    expenses_list = []
    for expense in user_expenses:
        expenses_list.append({
            'id': expense.id,
            'description': expense.description,
            'amount': expense.amount,
            'category': expense.category,
            'date': expense.date.strftime('%Y-%m-%d')
        })
    
    # Get monthly expense totals
    monthly_totals = {}
    for expense in user_expenses:
        month_key = expense.date.strftime('%Y-%m')
        if month_key not in monthly_totals:
            monthly_totals[month_key] = 0
        monthly_totals[month_key] += expense.amount
    
    # Convert to list format for the chart
    monthly_data = [{"month": k, "total": v} for k, v in monthly_totals.items()]
    monthly_data.sort(key=lambda x: x["month"])
    
    # Get category totals
    category_totals = {}
    for expense in user_expenses:
        if expense.category not in category_totals:
            category_totals[expense.category] = 0
        category_totals[expense.category] += expense.amount
    
    # Get top expenses
    top_expenses = sorted(expenses_list, key=lambda x: x['amount'], reverse=True)[:5]
    
    return jsonify({
        'expenses': expenses_list,
        'monthly_totals': monthly_data,
        'category_totals': category_totals,
        'top_expenses': top_expenses
    })

