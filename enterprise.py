"""
Master integration module for M6r Portfolio
Brings together all enterprise features
"""
from flask import Flask, jsonify, request
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class EnterprisePortfolio:
    """Enterprise-grade portfolio application"""
    
    def __init__(self, app=None):
        self.app = app
        if app:
            self.init_app(app)
    
    def init_app(self, app):
        """Initialize all enterprise features"""
        logger.info("Initializing Enterprise Portfolio")
        
        # 1. Database
        self._init_database(app)
        
        # 2. Caching
        self._init_cache(app)
        
        # 3. Rate Limiting
        self._init_rate_limiting(app)
        
        # 4. CORS
        self._init_cors(app)
        
        # 5. Authentication
        self._init_auth(app)
        
        # 6. Performance Monitoring
        self._init_monitoring(app)
        
        # 7. Webhooks
        self._init_webhooks(app)
        
        # 8. API Versioning
        self._init_api_versions(app)
        
        # 9. Search
        self._init_search(app)
        
        # 10. Background Tasks
        self._init_background_tasks(app)
        
        # 11. Admin Routes
        self._init_admin_routes(app)
        
        logger.info("Enterprise Portfolio initialized successfully")
    
    def _init_database(self, app):
        """Initialize database"""
        from models import db
        db.init_app(app)
        
        with app.app_context():
            db.create_all()
        
        logger.info("Database initialized")
    
    def _init_cache(self, app):
        """Initialize caching"""
        from cache import cache_manager
        
        cache_type = app.config.get('CACHE_TYPE', 'simple')
        
        if cache_type == 'redis':
            cache_manager.init('redis',
                host=app.config.get('CACHE_REDIS_HOST', 'localhost'),
                port=app.config.get('CACHE_REDIS_PORT', 6379),
                db=app.config.get('CACHE_REDIS_DB', 0)
            )
        elif cache_type == 'memcached':
            cache_manager.init('memcached',
                servers=app.config.get('CACHE_MEMCACHED_SERVERS', ['127.0.0.1:11211'])
            )
        else:
            cache_manager.init('simple')
        
        logger.info(f"Cache initialized: {cache_type}")
    
    def _init_rate_limiting(self, app):
        """Initialize rate limiting"""
        from middleware import init_rate_limiter
        init_rate_limiter(app)
        logger.info("Rate limiting initialized")
    
    def _init_cors(self, app):
        """Initialize CORS"""
        from middleware import init_cors
        
        origins = app.config.get('CORS_ORIGINS', ['*'])
        init_cors(app, origins=origins)
        
        logger.info("CORS initialized")
    
    def _init_auth(self, app):
        """Initialize authentication"""
        from auth import jwt_manager
        
        jwt_manager.secret_key = app.config.get('JWT_SECRET_KEY', 'dev-secret-key')
        jwt_manager.access_token_expires = app.config.get('JWT_ACCESS_TOKEN_EXPIRES', 3600)
        jwt_manager.refresh_token_expires = app.config.get('JWT_REFRESH_TOKEN_EXPIRES', 604800)
        
        logger.info("Authentication initialized")
    
    def _init_monitoring(self, app):
        """Initialize performance monitoring"""
        from monitoring import performance_middleware
        
        if app.config.get('ENABLE_PERFORMANCE_MONITORING', True):
            performance_middleware(app)
            logger.info("Performance monitoring initialized")
    
    def _init_webhooks(self, app):
        """Initialize webhooks"""
        from webhooks import webhook_manager
        
        # Register webhooks from config
        webhooks_config = app.config.get('WEBHOOKS', {})
        
        for name, config in webhooks_config.items():
            webhook_manager.register(
                name=name,
                url=config['url'],
                events=config['events'],
                secret=config.get('secret')
            )
        
        logger.info(f"Webhooks initialized: {len(webhooks_config)} registered")
    
    def _init_api_versions(self, app):
        """Initialize API versioning"""
        from api_versions import api_v1, api_v2
        
        app.register_blueprint(api_v1)
        app.register_blueprint(api_v2)
        
        logger.info("API versioning initialized: v1, v2")
    
    def _init_search(self, app):
        """Initialize search engine"""
        from search import search_engine
        from models import Project, Contact
        
        # Index existing data
        with app.app_context():
            projects = Project.query.all()
            for project in projects:
                search_engine.index_document('projects', project.to_dict())
        
        logger.info("Search engine initialized")
    
    def _init_background_tasks(self, app):
        """Initialize background tasks"""
        if app.config.get('ENABLE_BACKGROUND_TASKS', False):
            from automation import task_runner, ScheduledJobs
            
            # Add scheduled tasks
            task_runner.add_task(
                ScheduledJobs.cleanup_old_analytics,
                interval_seconds=86400,  # Daily
                name='cleanup_analytics'
            )
            
            task_runner.add_task(
                ScheduledJobs.update_cache,
                interval_seconds=3600,  # Hourly
                name='update_cache'
            )
            
            task_runner.start()
            logger.info("Background tasks initialized")
    
    def _init_admin_routes(self, app):
        """Initialize admin dashboard routes"""
        
        @app.route('/admin/metrics')
        def admin_metrics():
            """Admin metrics dashboard"""
            from monitoring import performance_monitor, system_monitor, health_checker
            from auth import admin_required
            
            # In production, add @admin_required decorator
            
            return jsonify({
                'performance': performance_monitor.get_metrics(),
                'system': system_monitor.get_all_metrics(),
                'health': health_checker.run_checks(),
                'slow_queries': performance_monitor.get_slow_queries(10)
            })
        
        @app.route('/admin/webhooks')
        def admin_webhooks():
            """Webhook management"""
            from webhooks import webhook_manager
            
            return jsonify({
                'stats': webhook_manager.get_stats(),
                'history': webhook_manager.get_history(50)
            })
        
        @app.route('/admin/cache')
        def admin_cache():
            """Cache statistics"""
            from cache import cache_manager
            
            return jsonify(cache_manager.get_stats())
        
        @app.route('/admin/cache/clear', methods=['POST'])
        def admin_cache_clear():
            """Clear cache"""
            from cache import cache_manager
            
            cache_manager.clear()
            return jsonify({'message': 'Cache cleared'})
        
        @app.route('/admin/search/reindex', methods=['POST'])
        def admin_search_reindex():
            """Reindex search data"""
            from search import search_engine
            from models import Project
            
            search_engine.clear_index('projects')
            
            projects = Project.query.all()
            for project in projects:
                search_engine.index_document('projects', project.to_dict())
            
            return jsonify({
                'message': 'Search reindexed',
                'count': len(projects)
            })
        
        logger.info("Admin routes initialized")


# Quick setup function
def create_enterprise_app(config=None):
    """
    Create Flask app with all enterprise features
    
    Usage:
        app = create_enterprise_app(config='production')
        app.run()
    """
    from flask import Flask
    import os
    
    app = Flask(__name__)
    
    # Load configuration
    if config == 'production':
        from config import ProductionConfig
        app.config.from_object(ProductionConfig)
    elif config == 'testing':
        from config import TestingConfig
        app.config.from_object(TestingConfig)
    else:
        from config import DevelopmentConfig
        app.config.from_object(DevelopmentConfig)
    
    # Create logs directory
    os.makedirs('logs', exist_ok=True)
    os.makedirs('backups', exist_ok=True)
    
    # Initialize enterprise features
    enterprise = EnterprisePortfolio(app)
    
    # Import main routes
    with app.app_context():
        import app as main_app
        
        # Copy routes from main app
        for rule in main_app.app.url_map.iter_rules():
            if rule.endpoint not in ['static']:
                view_func = main_app.app.view_functions[rule.endpoint]
                app.add_url_rule(
                    rule.rule,
                    endpoint=rule.endpoint,
                    view_func=view_func,
                    methods=rule.methods
                )
    
    return app


# Feature flags
class FeatureFlags:
    """Manage feature flags for gradual rollout"""
    
    def __init__(self):
        self.flags = {
            'caching': True,
            'rate_limiting': True,
            'cors': True,
            'jwt_auth': True,
            'api_keys': True,
            'two_factor': False,  # Disabled by default
            'webhooks': True,
            'performance_monitoring': True,
            'api_v2': True,
            'advanced_search': True,
            'background_tasks': False,  # Disabled by default
        }
    
    def is_enabled(self, feature):
        """Check if feature is enabled"""
        return self.flags.get(feature, False)
    
    def enable(self, feature):
        """Enable feature"""
        self.flags[feature] = True
        logger.info(f"Feature enabled: {feature}")
    
    def disable(self, feature):
        """Disable feature"""
        self.flags[feature] = False
        logger.info(f"Feature disabled: {feature}")
    
    def toggle(self, feature):
        """Toggle feature"""
        self.flags[feature] = not self.flags[feature]
        logger.info(f"Feature toggled: {feature} -> {self.flags[feature]}")


feature_flags = FeatureFlags()


# Health check endpoint
def register_health_check(app):
    """Register comprehensive health check endpoint"""
    
    @app.route('/health')
    def health_check():
        """Comprehensive health check"""
        from monitoring import health_checker
        
        result = health_checker.run_checks()
        status_code = 200 if result['healthy'] else 503
        
        return jsonify(result), status_code
    
    @app.route('/health/live')
    def liveness_check():
        """Kubernetes liveness probe"""
        return jsonify({'status': 'alive'}), 200
    
    @app.route('/health/ready')
    def readiness_check():
        """Kubernetes readiness probe"""
        from monitoring import health_checker
        
        result = health_checker.run_checks()
        status_code = 200 if result['healthy'] else 503
        
        return jsonify({'status': 'ready' if result['healthy'] else 'not ready'}), status_code


# Middleware registration
def register_middleware(app):
    """Register all middleware"""
    
    from middleware import (
        security_headers_middleware,
        request_id_middleware,
        track_request
    )
    
    security_headers_middleware(app)
    request_id_middleware(app)
    track_request(app)
    
    logger.info("Middleware registered")


# Error handlers
def register_error_handlers(app):
    """Register error handlers"""
    
    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({'error': 'Bad Request', 'message': str(e)}), 400
    
    @app.errorhandler(401)
    def unauthorized(e):
        return jsonify({'error': 'Unauthorized', 'message': 'Authentication required'}), 401
    
    @app.errorhandler(403)
    def forbidden(e):
        return jsonify({'error': 'Forbidden', 'message': 'Insufficient permissions'}), 403
    
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'error': 'Not Found', 'message': 'Resource not found'}), 404
    
    @app.errorhandler(429)
    def rate_limit_exceeded(e):
        return jsonify({'error': 'Rate Limit Exceeded', 'message': 'Too many requests'}), 429
    
    @app.errorhandler(500)
    def internal_error(e):
        logger.error(f"Internal error: {str(e)}")
        return jsonify({'error': 'Internal Server Error', 'message': 'An error occurred'}), 500
    
    @app.errorhandler(503)
    def service_unavailable(e):
        return jsonify({'error': 'Service Unavailable', 'message': 'Service temporarily unavailable'}), 503
    
    logger.info("Error handlers registered")


# Complete initialization
def initialize_portfolio_enterprise(app, enable_all=True):
    """
    Complete enterprise initialization
    
    Args:
        app: Flask application
        enable_all: Enable all features (default: True)
    """
    if enable_all:
        # Enable all features
        for feature in feature_flags.flags:
            feature_flags.enable(feature)
    
    # Initialize enterprise features
    enterprise = EnterprisePortfolio(app)
    
    # Register middleware
    register_middleware(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register health checks
    register_health_check(app)
    
    logger.info("Portfolio Enterprise fully initialized")
    
    return app


if __name__ == '__main__':
    # Create and run enterprise app
    app = create_enterprise_app(config='development')
    app.run(debug=True, port=5000)
