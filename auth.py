"""
Authentication and authorization system for M6r Portfolio
JWT-based authentication with role-based access control
"""
import jwt
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify, current_app
from werkzeug.security import generate_password_hash, check_password_hash
import secrets
import logging

logger = logging.getLogger(__name__)


class AuthManager:
    """Manage authentication and authorization"""
    
    def __init__(self, secret_key=None, algorithm='HS256'):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.refresh_tokens = {}  # In production, use Redis
    
    def generate_token(self, user_id, role='user', expires_in=3600):
        """
        Generate JWT access token
        
        Args:
            user_id: User identifier
            role: User role (user, admin, superadmin)
            expires_in: Token expiration in seconds
        
        Returns:
            JWT token string
        """
        payload = {
            'user_id': user_id,
            'role': role,
            'exp': datetime.utcnow() + timedelta(seconds=expires_in),
            'iat': datetime.utcnow(),
            'type': 'access'
        }
        
        token = jwt.encode(
            payload,
            self.secret_key,
            algorithm=self.algorithm
        )
        
        logger.info(f"Generated access token for user: {user_id}")
        return token
    
    def generate_refresh_token(self, user_id):
        """Generate refresh token"""
        token = secrets.token_urlsafe(32)
        self.refresh_tokens[token] = {
            'user_id': user_id,
            'created_at': datetime.utcnow()
        }
        return token
    
    def verify_token(self, token):
        """
        Verify and decode JWT token
        
        Returns:
            Decoded payload or None if invalid
        """
        try:
            payload = jwt.decode(
                token,
                self.secret_key,
                algorithms=[self.algorithm]
            )
            return payload
        except jwt.ExpiredSignatureError:
            logger.warning("Token expired")
            return None
        except jwt.InvalidTokenError:
            logger.warning("Invalid token")
            return None
    
    def refresh_access_token(self, refresh_token):
        """Exchange refresh token for new access token"""
        token_data = self.refresh_tokens.get(refresh_token)
        
        if not token_data:
            return None
        
        # Check if refresh token is too old (30 days)
        age = datetime.utcnow() - token_data['created_at']
        if age.days > 30:
            del self.refresh_tokens[refresh_token]
            return None
        
        # Generate new access token
        return self.generate_token(token_data['user_id'])
    
    def revoke_refresh_token(self, refresh_token):
        """Revoke refresh token"""
        return self.refresh_tokens.pop(refresh_token, None) is not None


# Global auth manager instance
auth_manager = None


def init_auth(app):
    """Initialize authentication"""
    global auth_manager
    auth_manager = AuthManager(
        secret_key=app.config.get('SECRET_KEY'),
        algorithm='HS256'
    )
    return auth_manager


# Decorators for route protection
def require_auth(f):
    """
    Require authentication for route
    
    Usage:
        @app.route('/api/protected')
        @require_auth
        def protected():
            return jsonify({'data': 'secret'})
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Get token from header
        auth_header = request.headers.get('Authorization')
        
        if not auth_header:
            return jsonify({'error': 'No authorization header'}), 401
        
        try:
            # Extract token (format: "Bearer <token>")
            token = auth_header.split(' ')[1]
        except IndexError:
            return jsonify({'error': 'Invalid authorization header'}), 401
        
        # Verify token
        payload = auth_manager.verify_token(token)
        
        if not payload:
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        # Add user info to request context
        request.user_id = payload['user_id']
        request.user_role = payload['role']
        
        return f(*args, **kwargs)
    
    return decorated_function


def require_role(required_role):
    """
    Require specific role for route
    
    Usage:
        @app.route('/api/admin')
        @require_auth
        @require_role('admin')
        def admin_only():
            return jsonify({'data': 'admin only'})
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            user_role = getattr(request, 'user_role', None)
            
            if not user_role:
                return jsonify({'error': 'Not authenticated'}), 401
            
            # Role hierarchy: superadmin > admin > user
            role_hierarchy = {'superadmin': 3, 'admin': 2, 'user': 1}
            
            user_level = role_hierarchy.get(user_role, 0)
            required_level = role_hierarchy.get(required_role, 999)
            
            if user_level < required_level:
                logger.warning(
                    f"Unauthorized access attempt: {user_role} < {required_role}"
                )
                return jsonify({'error': 'Insufficient permissions'}), 403
            
            return f(*args, **kwargs)
        
        return decorated_function
    return decorator


def optional_auth(f):
    """
    Optional authentication - adds user info if available
    
    Usage:
        @app.route('/api/data')
        @optional_auth
        def get_data():
            user_id = getattr(request, 'user_id', None)
            # Return different data based on auth status
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        
        if auth_header:
            try:
                token = auth_header.split(' ')[1]
                payload = auth_manager.verify_token(token)
                
                if payload:
                    request.user_id = payload['user_id']
                    request.user_role = payload['role']
            except Exception:
                pass  # Ignore errors, auth is optional
        
        return f(*args, **kwargs)
    
    return decorated_function


# API Key authentication
class APIKeyManager:
    """Manage API keys for programmatic access"""
    
    def __init__(self):
        self.keys = {}  # In production, use database
    
    def generate_key(self, name, permissions=None):
        """Generate new API key"""
        key = f"mk_{secrets.token_urlsafe(32)}"
        self.keys[key] = {
            'name': name,
            'permissions': permissions or [],
            'created_at': datetime.utcnow(),
            'last_used': None,
            'usage_count': 0
        }
        return key
    
    def verify_key(self, key):
        """Verify API key"""
        if key not in self.keys:
            return False
        
        # Update usage stats
        self.keys[key]['last_used'] = datetime.utcnow()
        self.keys[key]['usage_count'] += 1
        
        return True
    
    def revoke_key(self, key):
        """Revoke API key"""
        return self.keys.pop(key, None) is not None
    
    def get_key_info(self, key):
        """Get API key information"""
        return self.keys.get(key)


api_key_manager = APIKeyManager()


def require_api_key(f):
    """
    Require API key for route
    
    Usage:
        @app.route('/api/webhook')
        @require_api_key
        def webhook():
            return jsonify({'status': 'received'})
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        
        if not api_key:
            return jsonify({'error': 'API key required'}), 401
        
        if not api_key_manager.verify_key(api_key):
            logger.warning(f"Invalid API key attempt: {api_key[:10]}...")
            return jsonify({'error': 'Invalid API key'}), 401
        
        return f(*args, **kwargs)
    
    return decorated_function


# Password utilities
class PasswordManager:
    """Manage password hashing and verification"""
    
    @staticmethod
    def hash_password(password):
        """Hash password using werkzeug"""
        return generate_password_hash(password, method='pbkdf2:sha256')
    
    @staticmethod
    def verify_password(password_hash, password):
        """Verify password against hash"""
        return check_password_hash(password_hash, password)
    
    @staticmethod
    def generate_temp_password(length=12):
        """Generate temporary password"""
        return secrets.token_urlsafe(length)


password_manager = PasswordManager()


# Session management
class SessionManager:
    """Manage user sessions"""
    
    def __init__(self):
        self.sessions = {}
    
    def create_session(self, user_id, ip_address=None, user_agent=None):
        """Create new session"""
        session_id = secrets.token_urlsafe(32)
        self.sessions[session_id] = {
            'user_id': user_id,
            'created_at': datetime.utcnow(),
            'last_active': datetime.utcnow(),
            'ip_address': ip_address,
            'user_agent': user_agent
        }
        return session_id
    
    def validate_session(self, session_id):
        """Validate session"""
        session = self.sessions.get(session_id)
        
        if not session:
            return False
        
        # Check if session is too old (24 hours)
        age = datetime.utcnow() - session['created_at']
        if age.seconds > 86400:  # 24 hours
            del self.sessions[session_id]
            return False
        
        # Update last active
        session['last_active'] = datetime.utcnow()
        return True
    
    def destroy_session(self, session_id):
        """Destroy session"""
        return self.sessions.pop(session_id, None) is not None
    
    def get_user_sessions(self, user_id):
        """Get all sessions for user"""
        return [
            sid for sid, data in self.sessions.items()
            if data['user_id'] == user_id
        ]


session_manager = SessionManager()


# Two-factor authentication
class TwoFactorAuth:
    """Two-factor authentication support"""
    
    def __init__(self):
        self.pending_verifications = {}
    
    def generate_code(self, user_id):
        """Generate 6-digit verification code"""
        import random
        code = str(random.randint(100000, 999999))
        
        self.pending_verifications[user_id] = {
            'code': code,
            'created_at': datetime.utcnow(),
            'attempts': 0
        }
        
        return code
    
    def verify_code(self, user_id, code):
        """Verify 2FA code"""
        verification = self.pending_verifications.get(user_id)
        
        if not verification:
            return False
        
        # Check expiration (5 minutes)
        age = datetime.utcnow() - verification['created_at']
        if age.seconds > 300:
            del self.pending_verifications[user_id]
            return False
        
        # Check attempts (max 3)
        if verification['attempts'] >= 3:
            del self.pending_verifications[user_id]
            return False
        
        # Verify code
        if verification['code'] == code:
            del self.pending_verifications[user_id]
            return True
        
        verification['attempts'] += 1
        return False


two_factor_auth = TwoFactorAuth()
