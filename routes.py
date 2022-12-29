from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, create_access_token
from models import db, User, Expense, Category, Budget
from datetime import datetime, date
from sqlalchemy import func, extract

api = Blueprint('api', __name__)

@api.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if User.query.filter_by(username=data.get('username')).first():
        return jsonify({'error': 'Username already exists'}), 400
    
    if User.query.filter_by(email=data.get('email')).first():
        return jsonify({'error': 'Email already exists'}), 400
    
    user = User(
        username=data.get('username'),
        email=data.get('email')
    )
    user.set_password(data.get('password'))
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User created successfully', 'user': user.to_dict()}), 201

@api.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data.get('username')).first()
    
    if user and user.check_password(data.get('password')):
        access_token = create_access_token(identity=user.id)
        return jsonify({
            'access_token': access_token,
            'user': user.to_dict()
        }), 200
    
    return jsonify({'error': 'Invalid credentials'}), 401

@api.route('/expenses', methods=['GET'])
@jwt_required()
def get_expenses():
    user_id = get_jwt_identity()
    expenses = Expense.query.filter_by(user_id=user_id).order_by(Expense.date.desc()).all()
    return jsonify([expense.to_dict() for expense in expenses]), 200

@api.route('/expenses', methods=['POST'])
@jwt_required()
def create_expense():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    expense = Expense(
        user_id=user_id,
        category_id=data.get('category_id'),
        amount=data.get('amount'),
        description=data.get('description'),
        date=datetime.strptime(data.get('date'), '%Y-%m-%d').date()
    )
    
    db.session.add(expense)
    db.session.commit()
    
    return jsonify(expense.to_dict()), 201

@api.route('/expenses/<int:expense_id>', methods=['PUT'])
@jwt_required()
def update_expense(expense_id):
    user_id = get_jwt_identity()
    expense = Expense.query.filter_by(id=expense_id, user_id=user_id).first()
    
    if not expense:
        return jsonify({'error': 'Expense not found'}), 404
    
    data = request.get_json()
    expense.amount = data.get('amount', expense.amount)
    expense.description = data.get('description', expense.description)
    expense.category_id = data.get('category_id', expense.category_id)
    if data.get('date'):
        expense.date = datetime.strptime(data.get('date'), '%Y-%m-%d').date()
    
    db.session.commit()
    return jsonify(expense.to_dict()), 200

@api.route('/expenses/<int:expense_id>', methods=['DELETE'])
@jwt_required()
def delete_expense(expense_id):
    user_id = get_jwt_identity()
    expense = Expense.query.filter_by(id=expense_id, user_id=user_id).first()
    
    if not expense:
        return jsonify({'error': 'Expense not found'}), 404
    
    db.session.delete(expense)
    db.session.commit()
    
    return jsonify({'message': 'Expense deleted'}), 200

@api.route('/categories', methods=['GET'])
@jwt_required()
def get_categories():
    categories = Category.query.all()
    return jsonify([cat.to_dict() for cat in categories]), 200

@api.route('/categories', methods=['POST'])
@jwt_required()
def create_category():
    data = request.get_json()
    category = Category(
        name=data.get('name'),
        description=data.get('description'),
        color=data.get('color', '#3498db')
    )
    
    db.session.add(category)
    db.session.commit()
    
    return jsonify(category.to_dict()), 201

@api.route('/budgets', methods=['GET'])
@jwt_required()
def get_budgets():
    user_id = get_jwt_identity()
    budgets = Budget.query.filter_by(user_id=user_id).all()
    return jsonify([budget.to_dict() for budget in budgets]), 200

@api.route('/budgets', methods=['POST'])
@jwt_required()
def create_budget():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    budget = Budget(
        user_id=user_id,
        category_id=data.get('category_id'),
        amount=data.get('amount'),
        period=data.get('period', 'monthly'),
        start_date=datetime.strptime(data.get('start_date'), '%Y-%m-%d').date()
    )
    
    if data.get('end_date'):
        budget.end_date = datetime.strptime(data.get('end_date'), '%Y-%m-%d').date()
    
    db.session.add(budget)
    db.session.commit()
    
    return jsonify(budget.to_dict()), 201

@api.route('/analytics/summary', methods=['GET'])
@jwt_required()
def get_summary():
    user_id = get_jwt_identity()
    
    total_expenses = db.session.query(func.sum(Expense.amount)).filter_by(user_id=user_id).scalar() or 0
    
    expenses_by_category = db.session.query(
        Category.name,
        func.sum(Expense.amount).label('total')
    ).join(Expense).filter(Expense.user_id == user_id).group_by(Category.name).all()
    
    monthly_expenses = db.session.query(
        extract('year', Expense.date).label('year'),
        extract('month', Expense.date).label('month'),
        func.sum(Expense.amount).label('total')
    ).filter_by(user_id=user_id).group_by('year', 'month').order_by('year', 'month').all()
    
    return jsonify({
        'total_expenses': float(total_expenses),
        'by_category': [{'category': cat, 'total': float(total)} for cat, total in expenses_by_category],
        'monthly': [{'year': int(year), 'month': int(month), 'total': float(total)} for year, month, total in monthly_expenses]
    }), 200

# Initial project setup
# Add expense tracking models
# Add category management
# Add expense validation
# Improve API response format
# Add API documentation
# Resolve category assignment error
# Fix budget calculation
# Resolve database migration issue
# Fix expense amount validation
# Correct category color default
# Fix failing tests
# Add API endpoint tests
# Update README
# Add development configuration
# Configure CORS settings
# Configure logging
# Create budget vs actual comparison
# Create spending goals
# Implement soft deletes
# Improve data integrity
# Improve input sanitization
# Optimize expense retrieval
# Add lazy loading for relationships
# Refactor route handlers
# Add service layer
# Configure database models
# Add budget period support
# Refactor authentication logic
# Improve code organization
# Correct authentication token expiry
# Fix user registration validation
# Add unit tests for models
# Improve test coverage
# Add edge case tests
# Add production config
# Configure logging
# Add error handling middleware
# Implement expense sharing
# Add audit logging
# Optimize category loading
# Add expense templates
# Refactor route handlers
# Configure database models
# Add expense tracking models
# Fix date parsing issue
# Resolve category assignment error
# Correct category color default
# Fix user registration validation
# Add integration tests for routes
# Add edge case tests
# Add API documentation
# Update requirements.txt
# Configure CORS settings
# Configure logging
# Create spending goals
# Implement sorting options
# Improve error messages
# Optimize expense queries
# Implement JWT refresh tokens
# Improve input sanitization
# Optimize budget calculations
# Refactor models
# Fix code style issues
# Add category management
# Create expense search functionality
# Add monthly expense summary
# Add request logging
# Implement rate limiting
# Add unit tests for models
# Add edge case tests
# Add usage examples
# Configure logging
# Create budget vs actual comparison
# Implement expense tags
# Create spending goals
# Implement soft deletes
# Add password strength validation
# Add rate limiting
# Improve authentication security
# Optimize category loading
# Add lazy loading for relationships
# Create expense reports
# Improve code structure
# Update dependencies
# Set up authentication system
# Add category management
# Add pagination to expense list
# Improve API response format
# Implement rate limiting
# Add API documentation
# Fix date parsing issue
# Resolve category assignment error
# Correct category color default
# Add API endpoint tests
# Test authentication flow
# Add Docker configuration
# Implement expense filtering
# Implement expense sharing
# Implement caching
# Add response compression
# Improve data integrity
# Add password strength validation
# Improve input sanitization
# Add CSRF protection
# Improve authentication security
# Optimize expense retrieval
# Implement recurring expenses
# Improve code structure
# Add Flask framework
# Configure database models
# Add expense tracking models
# Implement budget tracking
# Refactor authentication logic
# Add input validation
# Implement rate limiting
# Correct authentication token expiry
# Add API endpoint tests
# Improve error messages
# Add request validation
# Optimize category queries
# Improve data integrity
# Improve input sanitization
# Implement secure password reset
# Optimize category loading
# Add lazy loading for relationships
# Refactor route handlers
# Set up authentication system
# Implement budget alerts
# Optimize database queries
# Add request logging
# Fix budget calculation
# Correct category color default
# Add unit tests for models
# Add test fixtures
# Add edge case tests
# Add code comments
# Add usage examples
# Update .gitignore
# Add Docker configuration
# Implement expense filtering
# Add spending trends analysis
# Create budget vs actual comparison
# Implement soft deletes
# Add database migrations
# Implement JWT refresh tokens
# Implement secure password reset
# Improve authentication security
# Add service layer
