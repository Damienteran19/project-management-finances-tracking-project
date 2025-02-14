-- Database Schema Backup

-- Table: budget

CREATE TABLE budget ( id SERIAL NOT NULL, user_id INTEGER NOT NULL, category VARCHAR(100) NOT NULL, amount NUMERIC(10, 2) NOT NULL, CONSTRAINT budget_pkey PRIMARY KEY (id) );

-- Data for budget
INSERT INTO budget (id, user_id, category, amount) VALUES (1, 1, 'Food', 100.00);
INSERT INTO budget (id, user_id, category, amount) VALUES (3, 1, 'Shopping', 150.00);

-- Table: expense

CREATE TABLE expense ( id SERIAL NOT NULL, user_id INTEGER NOT NULL, description VARCHAR(255) NOT NULL, amount NUMERIC(10, 2) NOT NULL, category VARCHAR(100) NOT NULL, date DATE NOT NULL, CONSTRAINT expense_pkey PRIMARY KEY (id) );

-- Data for expense
INSERT INTO expense (id, user_id, description, amount, category, date) VALUES (1, 1, 'bread', 120.00, 'Food', '2025-02-14');
INSERT INTO expense (id, user_id, description, amount, category, date) VALUES (2, 1, 'jjh', 1000.00, 'Entertainment', '2025-02-14');

-- Table: user

CREATE TABLE "user" ( id SERIAL NOT NULL, username VARCHAR(100) NOT NULL, email VARCHAR(100) NOT NULL, password_hash VARCHAR(255) NOT NULL, CONSTRAINT user_pkey PRIMARY KEY (id), CONSTRAINT user_email_key UNIQUE (email), CONSTRAINT user_username_key UNIQUE (username) );

-- Data for user
INSERT INTO "user" (id, username, email, password_hash) VALUES (1, 'hamid', 'hamid@gmail.com', '123456');


