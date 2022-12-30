import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///spendsmart.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-key-change-in-production'

# Add category color coding
# Create expense search functionality
# Add budget period support
# Add input validation
# Improve code organization
# Add edge case tests
# Document database schema
# Add expense categories endpoint
# Implement expense tags
# Add expense attachments
# Add filtering parameters
# Add request validation
# Add database constraints
# Add audit logging
# Add password strength validation
# Add rate limiting
# Improve authentication security
# Add database connection pooling
# Improve API response time
# Fix code style issues
# Initial project setup
# Add expense tracking models
# Optimize database queries
# Improve API response format
# Implement rate limiting
# Fix date parsing issue
# Fix expense deletion bug
# Fix failing tests
# Update README
# Document database schema
# Add development configuration
# Update .gitignore
# Create spending goals
# Improve error messages
# Optimize expense queries
# Add data export
# Extract business logic
# Add service layer
# Add type hints
# Update dependencies
# Add Flask framework
# Create expense CRUD operations
# Add expense validation
# Resolve database migration issue
# Document authentication flow
# Add usage examples
# Implement expense filtering
# Create budget vs actual comparison
# Add expense attachments
# Add database constraints
# Add session management
# Optimize expense retrieval
# Add database connection pooling
# Add lazy loading for relationships
# Improve API response time
# Add multi-currency support
# Add service layer
# Update Flask version
# Update documentation
# Configure database models
# Add expense tracking models
# Improve error handling
# Optimize database queries
# Add API documentation
# Document database schema
# Update environment variables
# Configure CORS settings
# Update .gitignore
# Add spending trends analysis
# Add database connection pooling
# Add background job processing
# Add type hints
# Update Flask version
# Improve code quality
# Implement user registration
# Implement date filtering for expenses
# Implement spending analytics
# Refactor authentication logic
# Add input validation
# Fix budget calculation
# Improve test coverage
# Update README
# Document database schema
# Add database migrations
# Add rate limiting
# Add lazy loading for relationships
# Add expense templates
# Add expense splitting
# Refactor route handlers
# Fix code style issues
# Initial project setup
# Implement user registration
# Add expense export functionality
# Fix date parsing issue
# Document authentication flow
# Update environment variables
# Add expense categories endpoint
# Add expense reminders
# Implement soft deletes
# Add database migrations
# Add rate limiting
# Improve authentication security
# Add background job processing
# Add data export
# Refactor models
# Update dependencies
# Fix deprecated warnings
# Clean up unused code
# Add linting rules
# Add expense tracking models
# Add category management
# Implement spending analytics
# Add monthly expense summary
# Improve code organization
# Resolve category assignment error
# Document authentication flow
# Add filtering parameters
# Optimize category queries
# Add rate limiting
# Add session management
# Add background job processing
# Create expense reports
# Add data export
# Add multi-currency support
# Refactor models
