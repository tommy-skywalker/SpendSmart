import unittest
from app import app
from models import db, User, Expense, Category, Budget

class ModelTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app = app.test_client()
        db.create_all()
    
    def tearDown(self):
        db.session.remove()
        db.drop_all()
    
    def test_user_creation(self):
        user = User(username='testuser', email='test@example.com')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        
        self.assertIsNotNone(user.id)
        self.assertTrue(user.check_password('password123'))
        self.assertFalse(user.check_password('wrongpassword'))
    
    def test_expense_creation(self):
        user = User(username='testuser', email='test@example.com')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        
        category = Category(name='Food', color='#e74c3c')
        db.session.add(category)
        db.session.commit()
        
        expense = Expense(user_id=user.id, category_id=category.id, amount=25.50, description='Lunch')
        db.session.add(expense)
        db.session.commit()
        
        self.assertIsNotNone(expense.id)
        self.assertEqual(float(expense.amount), 25.50)

