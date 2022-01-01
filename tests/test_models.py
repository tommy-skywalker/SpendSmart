"""
Tests for database models
"""

import pytest
from app import app, db
from models import User, Category, Transaction, Budget, Goal

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.drop_all()

def test_user_creation(client):
    """Test user creation"""
    with app.app_context():
        user = User(username='testuser', email='test@example.com')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        
        assert user.id is not None
        assert user.check_password('password123')
        assert not user.check_password('wrongpassword')

def test_transaction_creation(client):
    """Test transaction creation"""
    with app.app_context():
        user = User(username='testuser', email='test@example.com')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        
        transaction = Transaction(
            user_id=user.id,
            amount=100.50,
            transaction_type='expense',
            description='Test transaction'
        )
        db.session.add(transaction)
        db.session.commit()
        
        assert transaction.id is not None
        assert transaction.user_id == user.id

