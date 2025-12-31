"""
Security utilities for M6r Portfolio
"""
import re
from functools import wraps
from flask import request, jsonify
import bleach


# Email validation regex
EMAIL_REGEX = re.compile(
    r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
)


def validate_email(email):
    """Validate email format"""
    if not email:
        return False
    return bool(EMAIL_REGEX.match(email.strip()))


def validate_string(value, min_length=1, max_length=None):
    """Validate string length"""
    if not value or not isinstance(value, str):
        return False
    
    value = value.strip()
    if len(value) < min_length:
        return False
    
    if max_length and len(value) > max_length:
        return False
    
    return True


def sanitize_input(text):
    """Sanitize user input to prevent XSS"""
    if not text:
        return ''
    
    # Allow only safe HTML tags
    allowed_tags = []
    allowed_attrs = {}
    
    return bleach.clean(
        text,
        tags=allowed_tags,
        attributes=allowed_attrs,
        strip=True
    )


def validate_contact_form(data):
    """
    Validate contact form data
    Returns: (is_valid, errors_dict)
    """
    errors = {}
    
    # Validate name
    name = data.get('name', '').strip()
    if not validate_string(name, min_length=2, max_length=100):
        errors['name'] = 'Name must be between 2 and 100 characters'
    
    # Validate email
    email = data.get('email', '').strip()
    if not validate_email(email):
        errors['email'] = 'Invalid email format'
    
    # Validate message
    message = data.get('message', '').strip()
    if not validate_string(message, min_length=10, max_length=5000):
        errors['message'] = 'Message must be between 10 and 5000 characters'
    
    is_valid = len(errors) == 0
    return is_valid, errors


def validate_newsletter_email(email):
    """
    Validate newsletter email
    Returns: (is_valid, error_message)
    """
    email = email.strip() if email else ''
    
    if not email:
        return False, 'Email is required'
    
    if not validate_email(email):
        return False, 'Invalid email format'
    
    if len(email) > 120:
        return False, 'Email is too long'
    
    return True, None


def get_client_ip():
    """Get client IP address from request"""
    if request.environ.get('HTTP_X_FORWARDED_FOR'):
        return request.environ['HTTP_X_FORWARDED_FOR'].split(',')[0]
    return request.environ.get('REMOTE_ADDR', 'unknown')


def get_user_agent():
    """Get user agent from request"""
    return request.headers.get('User-Agent', 'unknown')[:255]


def rate_limit_key():
    """Generate rate limit key based on IP"""
    return get_client_ip()


def require_api_key(f):
    """Decorator to require API key for admin endpoints"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        
        # In production, check against environment variable
        # For now, just check if it exists
        if not api_key:
            return jsonify({'error': 'API key required'}), 401
        
        return f(*args, **kwargs)
    
    return decorated_function


def validate_json_request(required_fields=None):
    """
    Decorator to validate JSON request
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not request.is_json:
                return jsonify({
                    'error': 'Content-Type must be application/json'
                }), 400
            
            data = request.get_json()
            if not data:
                return jsonify({'error': 'Invalid JSON'}), 400
            
            if required_fields:
                missing = [
                    field for field in required_fields
                    if field not in data
                ]
                if missing:
                    return jsonify({
                        'error': f'Missing required fields: {", ".join(missing)}'
                    }), 400
            
            return f(*args, **kwargs)
        
        return decorated_function
    
    return decorator


# SQL Injection prevention helpers
def sanitize_sql_like(value):
    """Escape special characters in SQL LIKE queries"""
    if not value:
        return ''
    
    # Escape wildcards
    value = value.replace('\\', '\\\\')
    value = value.replace('%', '\\%')
    value = value.replace('_', '\\_')
    
    return value


# Password strength validation (for future user authentication)
def validate_password_strength(password):
    """
    Validate password strength
    Returns: (is_valid, message)
    """
    if not password or len(password) < 8:
        return False, 'Password must be at least 8 characters'
    
    if len(password) > 128:
        return False, 'Password is too long'
    
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in '!@#$%^&*()_+-=[]{}|;:,.<>?' for c in password)
    
    if not (has_upper and has_lower and has_digit):
        return False, ('Password must contain uppercase, lowercase, '
                      'and numbers')
    
    return True, None


# CSRF token helpers (for future implementation)
def generate_csrf_token():
    """Generate CSRF token"""
    import secrets
    return secrets.token_hex(32)


def validate_csrf_token(token):
    """Validate CSRF token"""
    # Implementation depends on session storage
    # This is a placeholder
    return bool(token)


# Content Security Policy headers
CSP_POLICY = {
    'default-src': ["'self'"],
    'script-src': ["'self'", "'unsafe-inline'", "https://cdn.jsdelivr.net"],
    'style-src': ["'self'", "'unsafe-inline'", "https://fonts.googleapis.com"],
    'font-src': ["'self'", "https://fonts.gstatic.com"],
    'img-src': ["'self'", "data:", "https:", "http:"],
    'connect-src': ["'self'"]
}


def get_csp_header():
    """Generate Content Security Policy header"""
    directives = []
    for directive, sources in CSP_POLICY.items():
        directives.append(f"{directive} {' '.join(sources)}")
    return '; '.join(directives)
