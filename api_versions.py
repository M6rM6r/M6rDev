"""
API Versioning system for M6r Portfolio
Support multiple API versions simultaneously
"""
from flask import Blueprint, jsonify, request
from functools import wraps
import logging

logger = logging.getLogger(__name__)


class APIVersion:
    """API Version manager"""
    
    def __init__(self, app=None):
        self.versions = {}
        self.default_version = None
        self.deprecation_warnings = {}
        
        if app:
            self.init_app(app)
    
    def init_app(self, app):
        """Initialize with Flask app"""
        self.app = app
        
        @app.before_request
        def check_api_version():
            """Check and set API version for request"""
            version = self._get_requested_version()
            request.api_version = version
            
            # Log deprecation warning if needed
            if version in self.deprecation_warnings:
                logger.warning(
                    f"API v{version} is deprecated: "
                    f"{self.deprecation_warnings[version]}"
                )
    
    def _get_requested_version(self):
        """Get requested API version from headers or URL"""
        # Check Accept header: application/vnd.m6r.v2+json
        accept = request.headers.get('Accept', '')
        if '.v' in accept:
            try:
                version = accept.split('.v')[1].split('+')[0]
                return version
            except:
                pass
        
        # Check custom header: X-API-Version: v2
        version_header = request.headers.get('X-API-Version', '')
        if version_header:
            return version_header.replace('v', '')
        
        # Check URL prefix: /api/v2/contacts
        path = request.path
        if '/api/v' in path:
            try:
                version = path.split('/api/v')[1].split('/')[0]
                return version
            except:
                pass
        
        return self.default_version or '1'
    
    def register_version(self, version, deprecated=False, deprecation_message=None):
        """Register API version"""
        self.versions[version] = {
            'deprecated': deprecated,
            'routes': {}
        }
        
        if deprecated and deprecation_message:
            self.deprecation_warnings[version] = deprecation_message
        
        logger.info(f"Registered API version: v{version}")
    
    def set_default(self, version):
        """Set default API version"""
        self.default_version = version
        logger.info(f"Set default API version: v{version}")
    
    def version(self, version_num):
        """
        Decorator to specify endpoint version
        
        Usage:
            @app.route('/api/users')
            @api.version('2')
            def get_users_v2():
                return jsonify({'version': 2})
        """
        def decorator(f):
            @wraps(f)
            def decorated_function(*args, **kwargs):
                if request.api_version != version_num:
                    return jsonify({
                        'error': 'Version mismatch',
                        'requested': request.api_version,
                        'required': version_num
                    }), 400
                
                return f(*args, **kwargs)
            
            return decorated_function
        return decorator


# API v1 Blueprint
api_v1 = Blueprint('api_v1', __name__, url_prefix='/api/v1')

@api_v1.route('/contacts', methods=['GET'])
def get_contacts_v1():
    """Get contacts - API v1"""
    from models import Contact
    contacts = Contact.query.all()
    return jsonify({
        'version': 1,
        'data': [c.to_dict() for c in contacts]
    })

@api_v1.route('/contacts', methods=['POST'])
def create_contact_v1():
    """Create contact - API v1"""
    from models import db, Contact
    
    data = request.get_json()
    contact = Contact(
        name=data['name'],
        email=data['email'],
        message=data.get('message', '')
    )
    db.session.add(contact)
    db.session.commit()
    
    return jsonify({
        'version': 1,
        'data': contact.to_dict()
    }), 201

@api_v1.route('/projects', methods=['GET'])
def get_projects_v1():
    """Get projects - API v1"""
    from models import Project
    projects = Project.query.all()
    return jsonify({
        'version': 1,
        'data': [p.to_dict() for p in projects]
    })


# API v2 Blueprint (enhanced)
api_v2 = Blueprint('api_v2', __name__, url_prefix='/api/v2')

@api_v2.route('/contacts', methods=['GET'])
def get_contacts_v2():
    """Get contacts with pagination - API v2"""
    from models import Contact
    
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    pagination = Contact.query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    return jsonify({
        'version': 2,
        'data': [c.to_dict() for c in pagination.items],
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages
        }
    })

@api_v2.route('/contacts', methods=['POST'])
def create_contact_v2():
    """Create contact with validation - API v2"""
    from models import db, Contact
    from security import validate_email, sanitize_input
    
    data = request.get_json()
    
    # Validate
    if not validate_email(data.get('email', '')):
        return jsonify({
            'error': 'Invalid email address'
        }), 400
    
    # Sanitize
    name = sanitize_input(data.get('name', ''))
    message = sanitize_input(data.get('message', ''))
    
    contact = Contact(
        name=name,
        email=data['email'],
        message=message,
        phone=data.get('phone'),
        subject=data.get('subject')
    )
    db.session.add(contact)
    db.session.commit()
    
    # Trigger webhook
    from webhooks import webhook_manager
    webhook_manager.send('contact_created', contact.to_dict())
    
    return jsonify({
        'version': 2,
        'data': contact.to_dict(),
        'message': 'Contact created successfully'
    }), 201

@api_v2.route('/projects', methods=['GET'])
def get_projects_v2():
    """Get projects with filtering - API v2"""
    from models import Project
    
    # Filtering
    category = request.args.get('category')
    status = request.args.get('status')
    
    query = Project.query
    
    if category:
        query = query.filter_by(category=category)
    
    if status:
        query = query.filter_by(status=status)
    
    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    pagination = query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    return jsonify({
        'version': 2,
        'data': [p.to_dict() for p in pagination.items],
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages
        },
        'filters': {
            'category': category,
            'status': status
        }
    })

@api_v2.route('/projects/<int:project_id>', methods=['GET'])
def get_project_v2(project_id):
    """Get single project - API v2"""
    from models import Project
    
    project = Project.query.get_or_404(project_id)
    
    return jsonify({
        'version': 2,
        'data': project.to_dict()
    })

@api_v2.route('/stats', methods=['GET'])
def get_stats_v2():
    """Get statistics - API v2"""
    from models import Contact, Newsletter, Project, Analytics
    
    return jsonify({
        'version': 2,
        'data': {
            'contacts': Contact.query.count(),
            'subscribers': Newsletter.query.count(),
            'projects': Project.query.count(),
            'page_views': Analytics.query.count()
        }
    })


# Version negotiation helper
def negotiate_version():
    """Negotiate API version from request"""
    # Check URL
    if '/v1/' in request.path:
        return '1'
    elif '/v2/' in request.path:
        return '2'
    
    # Check header
    version = request.headers.get('X-API-Version', '').replace('v', '')
    if version in ['1', '2']:
        return version
    
    # Default to v2
    return '2'


# Response formatters for different versions
def format_response_v1(data, success=True):
    """Format response for API v1"""
    return jsonify({
        'success': success,
        'data': data
    })


def format_response_v2(data, success=True, message=None, meta=None):
    """Format response for API v2"""
    response = {
        'version': 2,
        'success': success,
        'data': data
    }
    
    if message:
        response['message'] = message
    
    if meta:
        response['meta'] = meta
    
    return jsonify(response)


# Migration helpers
class VersionMigrator:
    """Help migrate between API versions"""
    
    @staticmethod
    def v1_to_v2_contact(v1_data):
        """Migrate contact from v1 to v2 format"""
        return {
            'id': v1_data.get('id'),
            'name': v1_data.get('name'),
            'email': v1_data.get('email'),
            'message': v1_data.get('message'),
            'phone': v1_data.get('phone'),
            'subject': v1_data.get('subject', 'General Inquiry'),
            'created_at': v1_data.get('created_at'),
            'status': 'new'
        }
    
    @staticmethod
    def v2_to_v1_contact(v2_data):
        """Migrate contact from v2 to v1 format"""
        return {
            'id': v2_data.get('id'),
            'name': v2_data.get('name'),
            'email': v2_data.get('email'),
            'message': v2_data.get('message'),
            'created_at': v2_data.get('created_at')
        }
