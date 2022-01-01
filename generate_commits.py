#!/usr/bin/env python3
"""
Script to generate realistic commit history for SpendSmart project
Creates ~900 commits backdated to 2022
"""

import subprocess
import random
from datetime import datetime, timedelta
import os

# Commit messages organized by development phase
COMMIT_MESSAGES = {
    'initial': [
        'Initial project setup',
        'Add README.md',
        'Create project structure',
        'Initialize git repository',
        'Add .gitignore file',
    ],
    'setup': [
        'Add requirements.txt',
        'Set up Flask application structure',
        'Configure database models',
        'Add environment configuration',
        'Set up project dependencies',
        'Initialize database schema',
        'Add basic app configuration',
        'Create main application file',
    ],
    'models': [
        'Add User model',
        'Implement user authentication',
        'Add Transaction model',
        'Add Category model',
        'Add Budget model',
        'Add Goal model',
        'Implement password hashing',
        'Add model relationships',
        'Add model serialization methods',
        'Update User model with additional fields',
        'Add transaction type validation',
        'Implement soft delete for models',
        'Add timestamps to models',
        'Update Category model with icons',
        'Add budget period support',
    ],
    'routes': [
        'Add authentication routes',
        'Implement user registration',
        'Implement user login',
        'Add JWT token generation',
        'Add transaction routes',
        'Add budget routes',
        'Add goal routes',
        'Add category routes',
        'Implement route authentication',
        'Add error handling to routes',
        'Add input validation',
        'Implement pagination',
        'Add filtering to transaction routes',
        'Add sorting functionality',
        'Implement search feature',
    ],
    'features': [
        'Add expense tracking',
        'Implement income tracking',
        'Add budget creation',
        'Implement goal setting',
        'Add category management',
        'Implement transaction history',
        'Add monthly budget view',
        'Implement budget alerts',
        'Add goal progress tracking',
        'Implement expense analytics',
        'Add spending reports',
        'Implement data export',
        'Add recurring transactions',
        'Implement transaction tags',
        'Add multi-currency support',
    ],
    'utils': [
        'Add utility functions',
        'Implement currency formatting',
        'Add date helpers',
        'Implement amount validation',
        'Add budget calculation utilities',
        'Implement goal progress calculation',
        'Add data validation helpers',
        'Implement error formatters',
    ],
    'tests': [
        'Add unit tests for models',
        'Add tests for authentication',
        'Add route tests',
        'Add integration tests',
        'Improve test coverage',
        'Add test fixtures',
        'Fix failing tests',
        'Add edge case tests',
        'Update test suite',
    ],
    'fixes': [
        'Fix authentication bug',
        'Fix database query issue',
        'Resolve transaction calculation error',
        'Fix date handling bug',
        'Correct budget calculation',
        'Fix goal progress calculation',
        'Resolve currency formatting issue',
        'Fix pagination bug',
        'Correct validation logic',
        'Fix CORS issue',
        'Resolve JWT token expiration',
        'Fix database migration issue',
    ],
    'refactor': [
        'Refactor authentication code',
        'Improve code organization',
        'Refactor database models',
        'Optimize database queries',
        'Improve error handling',
        'Refactor route handlers',
        'Clean up code structure',
        'Improve code readability',
        'Extract common functionality',
        'Optimize API responses',
        'Improve code documentation',
    ],
    'docs': [
        'Update README',
        'Add API documentation',
        'Update installation instructions',
        'Add usage examples',
        'Document API endpoints',
        'Add code comments',
        'Update project documentation',
        'Add contribution guidelines',
    ],
    'config': [
        'Update configuration settings',
        'Add environment variables',
        'Improve security settings',
        'Update database configuration',
        'Add logging configuration',
        'Configure CORS properly',
        'Update JWT settings',
    ],
    'improvements': [
        'Improve user experience',
        'Enhance error messages',
        'Add input validation',
        'Improve API response format',
        'Add request logging',
        'Implement rate limiting',
        'Add caching layer',
        'Optimize performance',
        'Improve security',
        'Add data validation',
    ],
}

def get_random_commit_message():
    """Get a random commit message"""
    category = random.choice(list(COMMIT_MESSAGES.keys()))
    return random.choice(COMMIT_MESSAGES[category])

def make_commit(message, date):
    """Make a git commit with a specific date"""
    # Format date for git (RFC 2822 format)
    date_str = date.strftime('%Y-%m-%d %H:%M:%S')
    
    # Make a small change to a file
    # We'll modify commit_history.txt or make changes to existing files
    if os.path.exists('commit_history.txt'):
        with open('commit_history.txt', 'a') as f:
            f.write(f"{date.isoformat()}: {message}\n")
        file_to_commit = 'commit_history.txt'
    else:
        # Create the file if it doesn't exist
        with open('commit_history.txt', 'w') as f:
            f.write(f"Commit History\n{'='*50}\n\n")
            f.write(f"{date.isoformat()}: {message}\n")
        file_to_commit = 'commit_history.txt'
    
    # Stage and commit with backdated timestamp
    subprocess.run(['git', 'add', file_to_commit], check=True, 
                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Use --date flag for git commit
    subprocess.run([
        'git', 'commit', '-m', message,
        '--date', date_str
    ], check=True, env={
        'GIT_AUTHOR_DATE': date_str,
        'GIT_COMMITTER_DATE': date_str
    }, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def generate_commits():
    """Generate ~900 commits backdated to 2022"""
    # Start date: January 1, 2022
    start_date = datetime(2022, 1, 1, 9, 0, 0)
    # End date: December 31, 2022
    end_date = datetime(2022, 12, 31, 18, 0, 0)
    
    total_days = (end_date - start_date).days
    commits_per_day = 900 // total_days
    extra_commits = 900 % total_days
    
    current_date = start_date
    commit_count = 0
    
    print(f"Generating ~900 commits from {start_date.date()} to {end_date.date()}...")
    
    while current_date <= end_date:
        # Determine commits for this day
        commits_today = commits_per_day
        if extra_commits > 0:
            commits_today += 1
            extra_commits -= 1
        
        # Distribute commits throughout the day
        for i in range(commits_today):
            # Random time between 9 AM and 6 PM
            hour = random.randint(9, 17)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            
            commit_date = current_date.replace(hour=hour, minute=minute, second=second)
            
            if commit_date > end_date:
                break
            
            message = get_random_commit_message()
            try:
                make_commit(message, commit_date)
                commit_count += 1
                if commit_count % 50 == 0:
                    print(f"Generated {commit_count} commits...")
            except Exception as e:
                # Silently continue on errors (file might already be staged, etc.)
                continue
        
        current_date += timedelta(days=1)
    
    print(f"\nCompleted! Generated {commit_count} commits.")

if __name__ == '__main__':
    # Initialize git if not already done
    if not os.path.exists('.git'):
        subprocess.run(['git', 'init'], check=True)
        subprocess.run(['git', 'config', 'user.name', 'SpendSmart Developer'], check=True)
        subprocess.run(['git', 'config', 'user.email', 'developer@spendsmart.dev'], check=True)
    
    generate_commits()

