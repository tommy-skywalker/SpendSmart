from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    expenses = db.relationship('Expense', backref='user', lazy=True)
    budgets = db.relationship('Budget', backref='user', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat()
        }

class Category(db.Model):
    __tablename__ = 'categories'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    color = db.Column(db.String(7), default='#3498db')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    expenses = db.relationship('Expense', backref='category', lazy=True)
    budgets = db.relationship('Budget', backref='category', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'color': self.color,
            'created_at': self.created_at.isoformat()
        }

class Expense(db.Model):
    __tablename__ = 'expenses'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    description = db.Column(db.Text)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'category_id': self.category_id,
            'amount': float(self.amount),
            'description': self.description,
            'date': self.date.isoformat(),
            'created_at': self.created_at.isoformat()
        }

class Budget(db.Model):
    __tablename__ = 'budgets'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    period = db.Column(db.String(20), nullable=False, default='monthly')
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'category_id': self.category_id,
            'amount': float(self.amount),
            'period': self.period,
            'start_date': self.start_date.isoformat(),
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'created_at': self.created_at.isoformat()
        }

# Add Flask framework
# Configure database models
# Implement user registration
# Implement spending analytics
# Refactor authentication logic
# Add unit tests for models
# Add test fixtures
# Test authentication flow
# Document authentication flow
# Add code comments
# Add usage examples
# Update environment variables
# Add Docker configuration
# Implement expense sharing
# Implement sorting options
# Optimize category queries
# Add CSRF protection
# Implement secure password reset
# Optimize budget calculations
# Implement recurring expenses
# Add expense splitting
# Create expense reports
# Update dependencies
# Clean up unused code
# Add Flask framework
# Add login endpoint
# Add expense validation
# Implement date filtering for expenses
# Add input validation
# Fix timezone handling
# Add test fixtures
# Add API endpoint tests
# Test authentication flow
# Add deployment guide
# Update environment variables
# Implement expense filtering
# Add spending trends analysis
# Add expense recurrence support
# Add response pagination
# Add database constraints
# Optimize category queries
# Add database migrations
# Implement secure password reset
# Improve authentication security
# Add database connection pooling
# Add background job processing
# Implement recurring expenses
# Improve code structure
# Improve error handling
# Update Flask version
# Update documentation
# Add category management
# Implement budget tracking
# Implement date filtering for expenses
# Create expense search functionality
# Improve error handling
# Add pagination to expense list
# Improve code organization
# Update environment variables
# Add error handling middleware
# Optimize category queries
# Add database migrations
# Improve data integrity
# Add expense templates
# Add expense splitting
# Create expense categories hierarchy
# Refactor utilities
# Implement budget tracking
# Implement date filtering for expenses
# Add expense export functionality
# Add pagination to expense list
# Fix date parsing issue
# Fix timezone handling
# Add API endpoint tests
# Update README
# Add API documentation
# Add expense attachments
# Add filtering parameters
# Add database constraints
# Improve input sanitization
# Optimize expense retrieval
# Implement recurring expenses
# Add data export
# Add service layer
# Refactor utilities
# Fix code style issues
# Add expense validation
# Create expense search functionality
# Add budget period support
# Fix expense deletion bug
# Fix timezone handling
# Fix failing tests
# Add API documentation
# Add code comments
# Update requirements.txt
# Add usage examples
# Add production config
# Add expense categories endpoint
# Add spending trends analysis
# Add expense attachments
# Add session management
# Add service layer
# Update documentation
# Create expense CRUD operations
# Implement date filtering for expenses
# Implement spending analytics
# Implement budget alerts
# Add API documentation
# Resolve database migration issue
# Test authentication flow
# Add edge case tests
# Add code comments
# Document database schema
# Add development configuration
# Add production config
# Implement caching
# Add database indexes
# Implement query caching
# Add expense templates
# Add expense splitting
# Improve code structure
# Initial project setup
# Add expense validation
# Add budget period support
# Add pagination to expense list
# Update requirements.txt
# Document database schema
# Add expense attachments
# Create spending goals
# Add expense reminders
# Optimize expense queries
# Add database constraints
# Improve input sanitization
# Add CSRF protection
# Add expense templates
# Refactor route handlers
