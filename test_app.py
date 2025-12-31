"""
Unit tests for M6r Portfolio
"""
import unittest
import json
import os
import sys
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import app, PORTFOLIO
from security import (
    validate_email,
    validate_string,
    sanitize_input,
    validate_contact_form,
    validate_newsletter_email
)


class TestBasicRoutes(unittest.TestCase):
    """Test basic page routes"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def test_homepage(self):
        """Test homepage loads"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_about_page(self):
        """Test about page loads"""
        response = self.client.get('/about')
        self.assertEqual(response.status_code, 200)
    
    def test_services_page(self):
        """Test services page loads"""
        response = self.client.get('/services')
        self.assertEqual(response.status_code, 200)
    
    def test_pricing_page(self):
        """Test pricing page loads"""
        response = self.client.get('/pricing')
        self.assertEqual(response.status_code, 200)
    
    def test_contact_page(self):
        """Test contact page loads"""
        response = self.client.get('/contact')
        self.assertEqual(response.status_code, 200)
    
    def test_404_page(self):
        """Test 404 error handling"""
        response = self.client.get('/nonexistent')
        self.assertEqual(response.status_code, 404)


class TestAPIEndpoints(unittest.TestCase):
    """Test API endpoints"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def test_get_projects(self):
        """Test get projects API"""
        response = self.client.get('/api/projects')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)
    
    def test_get_skills(self):
        """Test get skills API"""
        response = self.client.get('/api/skills')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
    
    def test_get_stats(self):
        """Test get stats API"""
        response = self.client.get('/api/stats')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('projects_completed', data)
    
    def test_get_testimonials(self):
        """Test get testimonials API"""
        response = self.client.get('/api/testimonials')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
    
    def test_get_services(self):
        """Test get services API"""
        response = self.client.get('/api/services')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = self.client.get('/api/health')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'healthy')


class TestContactForm(unittest.TestCase):
    """Test contact form functionality"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def test_contact_valid_submission(self):
        """Test valid contact form submission"""
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'message': 'This is a test message with enough characters.'
        }
        response = self.client.post(
            '/api/contact',
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        result = json.loads(response.data)
        self.assertTrue(result['success'])
    
    def test_contact_missing_fields(self):
        """Test contact form with missing fields"""
        data = {
            'name': 'Test User',
            'email': 'test@example.com'
            # Missing message
        }
        response = self.client.post(
            '/api/contact',
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
    
    def test_contact_invalid_email(self):
        """Test contact form with invalid email"""
        data = {
            'name': 'Test User',
            'email': 'invalid-email',
            'message': 'This is a test message.'
        }
        response = self.client.post(
            '/api/contact',
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
    
    def test_contact_short_message(self):
        """Test contact form with too short message"""
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'message': 'Short'
        }
        response = self.client.post(
            '/api/contact',
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)


class TestNewsletter(unittest.TestCase):
    """Test newsletter functionality"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def test_newsletter_valid_subscription(self):
        """Test valid newsletter subscription"""
        data = {'email': 'newsletter@example.com'}
        response = self.client.post(
            '/api/newsletter',
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        result = json.loads(response.data)
        self.assertTrue(result['success'])
    
    def test_newsletter_invalid_email(self):
        """Test newsletter with invalid email"""
        data = {'email': 'invalid'}
        response = self.client.post(
            '/api/newsletter',
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
    
    def test_newsletter_missing_email(self):
        """Test newsletter without email"""
        data = {}
        response = self.client.post(
            '/api/newsletter',
            data=json.dumps(data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)


class TestValidation(unittest.TestCase):
    """Test validation functions"""
    
    def test_validate_email_valid(self):
        """Test valid email addresses"""
        self.assertTrue(validate_email('test@example.com'))
        self.assertTrue(validate_email('user.name@domain.co.uk'))
        self.assertTrue(validate_email('user+tag@example.com'))
    
    def test_validate_email_invalid(self):
        """Test invalid email addresses"""
        self.assertFalse(validate_email('invalid'))
        self.assertFalse(validate_email('test@'))
        self.assertFalse(validate_email('@example.com'))
        self.assertFalse(validate_email(''))
        self.assertFalse(validate_email(None))
    
    def test_validate_string(self):
        """Test string validation"""
        self.assertTrue(validate_string('test', min_length=2))
        self.assertFalse(validate_string('a', min_length=2))
        self.assertTrue(validate_string('test', max_length=10))
        self.assertFalse(validate_string('very long text', max_length=5))
    
    def test_sanitize_input(self):
        """Test input sanitization"""
        dangerous = '<script>alert("XSS")</script>'
        safe = sanitize_input(dangerous)
        self.assertNotIn('<script>', safe)
    
    def test_validate_contact_form_valid(self):
        """Test valid contact form data"""
        data = {
            'name': 'John Doe',
            'email': 'john@example.com',
            'message': 'This is a valid test message.'
        }
        is_valid, errors = validate_contact_form(data)
        self.assertTrue(is_valid)
        self.assertEqual(len(errors), 0)
    
    def test_validate_contact_form_invalid(self):
        """Test invalid contact form data"""
        data = {
            'name': 'J',
            'email': 'invalid',
            'message': 'Short'
        }
        is_valid, errors = validate_contact_form(data)
        self.assertFalse(is_valid)
        self.assertGreater(len(errors), 0)


class TestAdmin(unittest.TestCase):
    """Test admin endpoints"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def test_admin_dashboard(self):
        """Test admin dashboard"""
        response = self.client.get('/admin')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('stats', data)
    
    def test_admin_export(self):
        """Test admin data export"""
        response = self.client.get('/api/admin/export')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('contacts', data)
        self.assertIn('newsletter_subscribers', data)


class TestCategories(unittest.TestCase):
    """Test category endpoints"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def test_get_categories(self):
        """Test get categories"""
        response = self.client.get('/api/categories')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('categories', data)
        self.assertIsInstance(data['categories'], list)
    
    def test_get_skills_by_category(self):
        """Test get skills by category"""
        response = self.client.get('/api/skills/category/Backend')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['category'], 'Backend')
        self.assertIn('skills', data)


if __name__ == '__main__':
    # Create test results directory
    if not os.path.exists('test_results'):
        os.makedirs('test_results')
    
    # Run tests
    unittest.main(verbosity=2)
