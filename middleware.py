"""
Rate limiting and CORS middleware for M6r Portfolio
"""

import logging
from functools import wraps

from flask import jsonify, request
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

logger = logging.getLogger(__name__)

# Initialize rate limiter
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"],
    storage_uri="memory://",
)


def init_limiter(app):
    """Initialize rate limiter with app"""
    limiter.init_app(app)
    return limiter


def init_cors(app):
    """
    Initialize CORS with app
    Allows cross-origin requests from specified origins
    """
    allowed_origins = app.config.get("ALLOWED_ORIGINS", ["*"])

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": allowed_origins,
                "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
                "allow_headers": ["Content-Type", "Authorization", "X-API-Key"],
                "expose_headers": ["Content-Type", "X-Total-Count"],
                "supports_credentials": True,
                "max_age": 3600,
            }
        },
    )

    logger.info(f"CORS initialized for origins: {allowed_origins}")


# Rate limit decorators for different endpoints
def rate_limit_api(limit="60 per minute"):
    """
    Rate limit for API endpoints

    Usage:
        @app.route('/api/data')
        @rate_limit_api(limit="100 per minute")
        def get_data():
            return jsonify({'data': 'value'})
    """

    def decorator(f):
        return limiter.limit(limit)(f)

    return decorator


def rate_limit_auth(limit="5 per minute"):
    """
    Strict rate limit for authentication endpoints

    Usage:
        @app.route('/api/login')
        @rate_limit_auth(limit="5 per minute")
        def login():
            return jsonify({'token': 'xxx'})
    """

    def decorator(f):
        return limiter.limit(limit)(f)

    return decorator


def rate_limit_contact(limit="10 per hour"):
    """
    Rate limit for contact form

    Usage:
        @app.route('/api/contact')
        @rate_limit_contact(limit="10 per hour")
        def contact():
            return jsonify({'success': True})
    """

    def decorator(f):
        return limiter.limit(limit)(f)

    return decorator


# Custom rate limit exemption
def exempt_from_rate_limit(f):
    """
    Exempt route from rate limiting

    Usage:
        @app.route('/api/health')
        @exempt_from_rate_limit
        def health():
            return jsonify({'status': 'ok'})
    """
    return limiter.exempt(f)


# IP whitelist/blacklist
class IPFilter:
    """IP-based access control"""

    def __init__(self):
        self.whitelist = set()
        self.blacklist = set()

    def add_to_whitelist(self, ip):
        """Add IP to whitelist"""
        self.whitelist.add(ip)

    def add_to_blacklist(self, ip):
        """Add IP to blacklist"""
        self.blacklist.add(ip)

    def is_allowed(self, ip):
        """Check if IP is allowed"""
        if self.blacklist and ip in self.blacklist:
            return False
        if self.whitelist and ip not in self.whitelist:
            return False
        return True


ip_filter = IPFilter()


def require_ip_whitelist(f):
    """
    Require IP to be in whitelist

    Usage:
        @app.route('/admin/secret')
        @require_ip_whitelist
        def secret():
            return jsonify({'data': 'secret'})
    """

    @wraps(f)
    def decorated_function(*args, **kwargs):
        client_ip = get_remote_address()

        if not ip_filter.is_allowed(client_ip):
            logger.warning(f"Blocked access from IP: {client_ip}")
            return jsonify({"error": "Access denied"}), 403

        return f(*args, **kwargs)

    return decorated_function


# Rate limit error handler
def handle_rate_limit_error(e):
    """Custom error handler for rate limit exceeded"""
    logger.warning(f"Rate limit exceeded: {get_remote_address()}")
    return (
        jsonify(
            {
                "error": "Rate limit exceeded",
                "message": "Too many requests. Please try again later.",
                "retry_after": e.description,
            }
        ),
        429,
    )


# Request tracking
class RequestTracker:
    """Track requests per IP"""

    def __init__(self):
        self.requests = {}

    def track(self, ip, endpoint):
        """Track a request"""
        key = f"{ip}:{endpoint}"
        if key not in self.requests:
            self.requests[key] = 0
        self.requests[key] += 1

    def get_count(self, ip, endpoint):
        """Get request count"""
        key = f"{ip}:{endpoint}"
        return self.requests.get(key, 0)

    def reset(self, ip=None, endpoint=None):
        """Reset tracking"""
        if ip and endpoint:
            key = f"{ip}:{endpoint}"
            self.requests.pop(key, None)
        else:
            self.requests.clear()

    def get_stats(self):
        """Get tracking statistics"""
        return {
            "total_tracked": len(self.requests),
            "top_requesters": sorted(self.requests.items(), key=lambda x: x[1], reverse=True)[:10],
        }


request_tracker = RequestTracker()


# Middleware to track all requests
def track_request_middleware():
    """Track every request"""
    ip = get_remote_address()
    endpoint = request.endpoint or "unknown"
    request_tracker.track(ip, endpoint)


# Security headers middleware
def add_security_headers(response):
    """Add security headers to all responses"""
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response


# Performance timing middleware
def add_timing_header(response):
    """Add response time header"""
    if hasattr(request, "start_time"):
        import time

        elapsed = time.time() - request.start_time
        response.headers["X-Response-Time"] = f"{elapsed:.3f}s"
    return response
