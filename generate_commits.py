#!/usr/bin/env python3
"""
Script to generate many commits backdated to 2022
"""
import subprocess
import random
from datetime import datetime, timedelta
import os

# Commit messages for different types of changes
commit_messages = [
    # Initial setup
    "Initial project setup",
    "Add Flask framework",
    "Configure database models",
    "Set up authentication system",
    "Add expense tracking models",
    "Implement user registration",
    "Add login endpoint",
    "Create expense CRUD operations",
    "Add category management",
    "Implement budget tracking",
    
    # Features
    "Add expense validation",
    "Implement date filtering for expenses",
    "Add category color coding",
    "Create expense search functionality",
    "Add budget period support",
    "Implement spending analytics",
    "Add monthly expense summary",
    "Create category-wise spending report",
    "Add expense export functionality",
    "Implement budget alerts",
    
    # Improvements
    "Refactor authentication logic",
    "Improve error handling",
    "Add input validation",
    "Optimize database queries",
    "Add pagination to expense list",
    "Improve API response format",
    "Add request logging",
    "Implement rate limiting",
    "Add API documentation",
    "Improve code organization",
    
    # Bug fixes
    "Fix date parsing issue",
    "Fix expense deletion bug",
    "Resolve category assignment error",
    "Fix budget calculation",
    "Correct authentication token expiry",
    "Fix timezone handling",
    "Resolve database migration issue",
    "Fix expense amount validation",
    "Correct category color default",
    "Fix user registration validation",
    
    # Testing
    "Add unit tests for models",
    "Add integration tests for routes",
    "Improve test coverage",
    "Add test fixtures",
    "Fix failing tests",
    "Add API endpoint tests",
    "Test authentication flow",
    "Add edge case tests",
    
    # Documentation
    "Update README",
    "Add API documentation",
    "Document authentication flow",
    "Add code comments",
    "Update requirements.txt",
    "Add deployment guide",
    "Document database schema",
    "Add usage examples",
    
    # Configuration
    "Update environment variables",
    "Add development configuration",
    "Configure CORS settings",
    "Add production config",
    "Update .gitignore",
    "Add Docker configuration",
    "Configure logging",
    "Add error handling middleware",
    
    # Features continued
    "Add expense categories endpoint",
    "Implement expense filtering",
    "Add spending trends analysis",
    "Create budget vs actual comparison",
    "Add expense recurrence support",
    "Implement expense tags",
    "Add expense attachments",
    "Create spending goals",
    "Add expense reminders",
    "Implement expense sharing",
    
    # UI/API improvements
    "Improve API response structure",
    "Add response pagination",
    "Implement sorting options",
    "Add filtering parameters",
    "Improve error messages",
    "Add request validation",
    "Implement caching",
    "Add response compression",
    
    # Database
    "Add database indexes",
    "Optimize expense queries",
    "Add database constraints",
    "Implement soft deletes",
    "Add audit logging",
    "Optimize category queries",
    "Add database migrations",
    "Improve data integrity",
    
    # Security
    "Add password strength validation",
    "Implement JWT refresh tokens",
    "Add rate limiting",
    "Improve input sanitization",
    "Add CSRF protection",
    "Implement secure password reset",
    "Add session management",
    "Improve authentication security",
    
    # Performance
    "Optimize expense retrieval",
    "Add database connection pooling",
    "Implement query caching",
    "Optimize category loading",
    "Add lazy loading for relationships",
    "Improve API response time",
    "Optimize budget calculations",
    "Add background job processing",
    
    # Additional features
    "Add expense templates",
    "Implement recurring expenses",
    "Add expense splitting",
    "Create expense reports",
    "Add data export",
    "Implement expense import",
    "Add multi-currency support",
    "Create expense categories hierarchy",
    
    # Refactoring
    "Refactor route handlers",
    "Extract business logic",
    "Improve code structure",
    "Add service layer",
    "Refactor models",
    "Improve error handling",
    "Add type hints",
    "Refactor utilities",
    
    # Maintenance
    "Update dependencies",
    "Fix deprecated warnings",
    "Update Flask version",
    "Clean up unused code",
    "Improve code quality",
    "Add linting rules",
    "Fix code style issues",
    "Update documentation",
]

def make_commit(message, date_str):
    """Make a git commit with a specific date"""
    # Make a small change to a file
    with open('app.py', 'a') as f:
        f.write(f'\n# {message}\n')
    
    subprocess.run(['git', 'add', '.'], check=True)
    subprocess.run(['git', 'commit', '-m', message, '--date', date_str], check=True)

def generate_commits():
    """Generate commits throughout 2022"""
    start_date = datetime(2022, 1, 1)
    end_date = datetime(2022, 12, 31)
    
    # Generate approximately 900 commits
    total_commits = 900
    days = (end_date - start_date).days
    
    commits_per_day = total_commits // days
    extra_commits = total_commits % days
    
    current_date = start_date
    commit_count = 0
    message_index = 0
    
    print(f"Generating {total_commits} commits from {start_date.date()} to {end_date.date()}...")
    
    while current_date <= end_date and commit_count < total_commits:
        # Determine how many commits for this day
        commits_today = commits_per_day
        if extra_commits > 0:
            commits_today += 1
            extra_commits -= 1
        
        # Make commits throughout the day
        for i in range(commits_today):
            if commit_count >= total_commits:
                break
            
            # Random time during the day
            hour = random.randint(9, 18)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            
            commit_date = current_date.replace(hour=hour, minute=minute, second=second)
            date_str = commit_date.strftime('%Y-%m-%d %H:%M:%S')
            
            message = commit_messages[message_index % len(commit_messages)]
            message_index += 1
            
            try:
                make_commit(message, date_str)
                commit_count += 1
                if commit_count % 50 == 0:
                    print(f"Generated {commit_count} commits...")
            except Exception as e:
                print(f"Error making commit: {e}")
                # Continue with next commit
        
        current_date += timedelta(days=1)
    
    print(f"Completed! Generated {commit_count} commits.")

if __name__ == '__main__':
    generate_commits()

