from datetime import datetime, timedelta
from models import db, Category
import random

def seed_default_categories():
    """Create default expense categories"""
    default_categories = [
        {'name': 'Food & Dining', 'description': 'Restaurants, groceries, and food delivery', 'color': '#e74c3c'},
        {'name': 'Transportation', 'description': 'Gas, public transport, rideshare', 'color': '#3498db'},
        {'name': 'Shopping', 'description': 'Clothing, electronics, general shopping', 'color': '#9b59b6'},
        {'name': 'Bills & Utilities', 'description': 'Electricity, water, internet, phone', 'color': '#f39c12'},
        {'name': 'Entertainment', 'description': 'Movies, games, subscriptions', 'color': '#1abc9c'},
        {'name': 'Healthcare', 'description': 'Medical expenses, pharmacy', 'color': '#e67e22'},
        {'name': 'Education', 'description': 'Courses, books, training', 'color': '#34495e'},
        {'name': 'Travel', 'description': 'Hotels, flights, vacation expenses', 'color': '#16a085'},
        {'name': 'Other', 'description': 'Miscellaneous expenses', 'color': '#95a5a6'}
    ]
    
    for cat_data in default_categories:
        if not Category.query.filter_by(name=cat_data['name']).first():
            category = Category(**cat_data)
            db.session.add(category)
    
    db.session.commit()

def calculate_monthly_total(user_id, year, month):
    """Calculate total expenses for a user in a specific month"""
    from models import Expense
    from sqlalchemy import func, extract
    
    total = db.session.query(func.sum(Expense.amount)).filter(
        Expense.user_id == user_id,
        extract('year', Expense.date) == year,
        extract('month', Expense.date) == month
    ).scalar()
    
    return float(total) if total else 0.0

def get_spending_trend(user_id, months=6):
    """Get spending trend for the last N months"""
    from models import Expense
    from sqlalchemy import func, extract
    from datetime import datetime, timedelta
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=months * 30)
    
    results = db.session.query(
        extract('year', Expense.date).label('year'),
        extract('month', Expense.date).label('month'),
        func.sum(Expense.amount).label('total')
    ).filter(
        Expense.user_id == user_id,
        Expense.date >= start_date.date()
    ).group_by('year', 'month').order_by('year', 'month').all()
    
    return [{'year': int(year), 'month': int(month), 'total': float(total)} for year, month, total in results]

# Create expense CRUD operations
# Implement budget tracking
# Create category-wise spending report
# Add expense export functionality
# Optimize database queries
# Add pagination to expense list
# Fix expense deletion bug
# Update requirements.txt
# Add production config
# Add expense recurrence support
# Improve API response structure
# Implement caching
# Implement JWT refresh tokens
# Implement query caching
# Optimize category loading
# Add expense templates
# Add multi-currency support
# Create expense categories hierarchy
# Add type hints
# Refactor utilities
# Implement user registration
# Create expense CRUD operations
# Implement budget tracking
# Add category color coding
# Create expense search functionality
# Create category-wise spending report
# Add expense export functionality
# Implement budget alerts
# Add request logging
# Fix expense amount validation
# Add integration tests for routes
# Document authentication flow
# Create budget vs actual comparison
# Add expense reminders
# Improve API response structure
# Add database indexes
# Improve data integrity
# Improve input sanitization
# Add session management
# Optimize budget calculations
# Create expense reports
# Refactor utilities
# Add login endpoint
# Add request logging
# Implement rate limiting
# Fix expense deletion bug
# Fix timezone handling
# Add unit tests for models
# Add test fixtures
# Add API endpoint tests
# Add development configuration
# Update .gitignore
# Add Docker configuration
# Add expense recurrence support
# Implement expense tags
# Implement expense sharing
# Improve API response structure
# Add response compression
# Add database indexes
# Implement query caching
# Optimize category loading
# Implement recurring expenses
# Add data export
# Refactor route handlers
# Add type hints
# Improve code quality
# Initial project setup
# Implement user registration
# Add login endpoint
# Add budget period support
# Implement budget alerts
# Fix budget calculation
# Correct category color default
# Fix user registration validation
# Improve test coverage
# Add test fixtures
# Implement expense filtering
# Implement sorting options
# Implement caching
# Optimize category queries
# Add CSRF protection
# Optimize budget calculations
# Add expense templates
# Implement expense import
# Create expense categories hierarchy
# Refactor route handlers
# Refactor models
# Fix deprecated warnings
# Clean up unused code
# Add linting rules
# Add login endpoint
# Improve error handling
# Optimize database queries
# Add request logging
# Improve code organization
# Fix expense amount validation
# Update environment variables
# Add error handling middleware
# Create budget vs actual comparison
# Implement expense tags
# Improve API response structure
# Add response pagination
# Implement sorting options
# Add filtering parameters
# Improve error messages
# Add database indexes
# Optimize expense queries
# Implement soft deletes
# Add audit logging
# Implement secure password reset
# Implement query caching
# Add background job processing
# Extract business logic
# Refactor models
# Improve error handling
# Refactor utilities
# Improve code quality
# Add expense validation
# Create expense search functionality
# Add monthly expense summary
# Create category-wise spending report
# Add request logging
# Improve code organization
# Fix budget calculation
# Fix timezone handling
# Improve test coverage
# Add test fixtures
# Fix failing tests
# Add API documentation
# Implement expense filtering
# Add expense recurrence support
# Implement expense tags
# Create spending goals
# Add response pagination
# Implement sorting options
# Add filtering parameters
# Optimize expense queries
# Add CSRF protection
# Optimize expense retrieval
# Implement recurring expenses
# Create expense reports
# Implement expense import
# Fix code style issues
# Add Flask framework
# Add login endpoint
# Implement date filtering for expenses
# Add category color coding
# Create category-wise spending report
# Refactor authentication logic
# Improve API response format
# Implement rate limiting
# Add API documentation
# Fix expense deletion bug
# Correct authentication token expiry
# Fix expense amount validation
# Add integration tests for routes
# Fix failing tests
# Add API endpoint tests
# Update README
# Add API documentation
# Update environment variables
# Add production config
# Configure logging
# Add error handling middleware
# Add response pagination
# Implement sorting options
# Improve error messages
# Implement caching
# Add audit logging
# Add password strength validation
# Add database connection pooling
# Optimize category loading
# Add lazy loading for relationships
# Create expense categories hierarchy
# Extract business logic
