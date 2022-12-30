from flask import Flask
from flask_cors import CORS
from config import Config
from models import db
from routes import api

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

db.init_app(app)
app.register_blueprint(api, url_prefix='/api')

@app.route('/')
def index():
    return {'message': 'SpendSmart API', 'version': '1.0.0'}

@app.before_first_request
def create_tables():
    db.create_all()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)

# Set up authentication system
# Add login endpoint
# Implement budget alerts
# Add request logging
# Implement rate limiting
# Fix date parsing issue
# Correct authentication token expiry
# Fix user registration validation
# Add integration tests for routes
# Improve test coverage
# Add API documentation
# Update .gitignore
# Add spending trends analysis
# Add response pagination
# Improve error messages
# Add response compression
# Add database migrations
# Add background job processing
# Implement expense import
# Extract business logic
# Refactor models
# Fix deprecated warnings
# Improve code quality
# Set up authentication system
# Implement spending analytics
# Resolve category assignment error
# Fix budget calculation
# Resolve database migration issue
# Correct category color default
# Add API documentation
# Add code comments
# Update requirements.txt
# Add usage examples
# Configure CORS settings
# Add expense categories endpoint
# Add expense attachments
# Add filtering parameters
# Implement soft deletes
# Add password strength validation
# Optimize expense retrieval
# Add lazy loading for relationships
# Improve API response time
# Add multi-currency support
# Create expense categories hierarchy
# Refactor models
# Fix code style issues
# Add category color coding
# Add budget period support
# Add monthly expense summary
# Create category-wise spending report
# Implement budget alerts
# Refactor authentication logic
# Add input validation
# Optimize database queries
# Add API documentation
# Fix budget calculation
# Update README
# Add code comments
# Add production config
# Add spending trends analysis
# Add expense reminders
# Add response pagination
# Add filtering parameters
# Implement soft deletes
# Add password strength validation
# Add rate limiting
# Improve authentication security
# Add background job processing
# Implement expense import
# Improve error handling
# Fix deprecated warnings
# Set up authentication system
# Create expense CRUD operations
# Add category color coding
# Implement spending analytics
# Refactor authentication logic
# Correct authentication token expiry
# Resolve database migration issue
# Fix failing tests
# Test authentication flow
# Update requirements.txt
# Add production config
# Add Docker configuration
# Add error handling middleware
# Add expense categories endpoint
# Add expense reminders
# Implement expense sharing
# Improve API response structure
# Add response pagination
# Add database indexes
# Optimize expense queries
# Add audit logging
# Add database migrations
# Implement JWT refresh tokens
# Implement secure password reset
# Add session management
# Implement query caching
# Add multi-currency support
# Improve error handling
# Initial project setup
# Add Flask framework
# Configure database models
# Add category color coding
# Add expense export functionality
# Correct authentication token expiry
# Resolve database migration issue
# Add test fixtures
# Add edge case tests
# Document authentication flow
# Add deployment guide
# Configure logging
# Add expense recurrence support
# Create spending goals
# Add request validation
# Optimize category loading
# Optimize budget calculations
# Add data export
# Implement expense import
# Create expense categories hierarchy
# Update dependencies
# Fix deprecated warnings
# Add linting rules
# Set up authentication system
# Add category management
# Add category color coding
# Add budget period support
# Improve error handling
# Resolve category assignment error
# Fix expense amount validation
# Add integration tests for routes
# Add deployment guide
# Add Docker configuration
# Configure logging
# Add error handling middleware
# Add spending trends analysis
# Implement expense sharing
# Add database constraints
# Add audit logging
# Implement JWT refresh tokens
# Add session management
# Add database connection pooling
# Improve API response time
# Refactor utilities
# Improve code quality
# Configure database models
# Implement user registration
# Create expense CRUD operations
# Implement budget tracking
# Add expense export functionality
# Improve error handling
# Add input validation
# Fix date parsing issue
# Resolve database migration issue
# Improve test coverage
# Add deployment guide
# Add development configuration
# Add expense categories endpoint
# Implement expense tags
# Implement expense sharing
# Improve API response structure
# Add response compression
# Add database indexes
# Improve data integrity
# Implement query caching
# Optimize budget calculations
# Implement recurring expenses
# Add expense splitting
# Improve error handling
