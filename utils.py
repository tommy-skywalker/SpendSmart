"""
Utility functions for SpendSmart
"""

from datetime import datetime, timedelta
from decimal import Decimal

def calculate_budget_remaining(budget, transactions):
    """Calculate remaining budget amount"""
    spent = sum(
        float(t.amount) for t in transactions 
        if t.transaction_type == 'expense' and t.category_id == budget.category_id
    )
    return float(budget.amount) - spent

def calculate_goal_progress(goal):
    """Calculate goal progress percentage"""
    if goal.target_amount == 0:
        return 0
    return (goal.current_amount / goal.target_amount) * 100

def format_currency(amount, currency='USD'):
    """Format amount as currency"""
    if currency == 'USD':
        return f"${amount:,.2f}"
    return f"{amount:,.2f} {currency}"

def get_month_range(year, month):
    """Get start and end dates for a given month"""
    start = datetime(year, month, 1)
    if month == 12:
        end = datetime(year + 1, 1, 1) - timedelta(days=1)
    else:
        end = datetime(year, month + 1, 1) - timedelta(days=1)
    return start, end

def validate_amount(amount):
    """Validate amount is positive"""
    try:
        amount = float(amount)
        return amount > 0
    except (ValueError, TypeError):
        return False

