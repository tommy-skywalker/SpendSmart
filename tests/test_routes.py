import unittest
import json
from app import app
from models import db, User, Category

class RouteTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        app.config['JWT_SECRET_KEY'] = 'test-secret-key'
        self.app = app.test_client()
        db.create_all()
        
        # Create test user
        user = User(username='testuser', email='test@example.com')
        user.set_password('password123')
        db.session.add(user)
        
        # Create test category
        category = Category(name='Food', color='#e74c3c')
        db.session.add(category)
        db.session.commit()
    
    def tearDown(self):
        db.session.remove()
        db.drop_all()
    
    def test_register(self):
        response = self.app.post('/api/auth/register',
            data=json.dumps({'username': 'newuser', 'email': 'new@example.com', 'password': 'password123'}),
            content_type='application/json')
        self.assertEqual(response.status_code, 201)
    
    def test_login(self):
        response = self.app.post('/api/auth/login',
            data=json.dumps({'username': 'testuser', 'password': 'password123'}),
            content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('access_token', data)

