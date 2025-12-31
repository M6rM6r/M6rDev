"""
Advanced caching utilities for M6r Portfolio
Supports multiple backends: Simple, Redis, Memcached
"""
from flask_caching import Cache
from functools import wraps
import hashlib
import json

cache = Cache()


def init_cache(app):
    """Initialize caching with app configuration"""
    cache.init_app(app)
    return cache


def make_cache_key(*args, **kwargs):
    """Generate cache key from arguments"""
    key_parts = [str(arg) for arg in args]
    key_parts.extend([f"{k}={v}" for k, v in sorted(kwargs.items())])
    key_string = ":".join(key_parts)
    return hashlib.md5(key_string.encode()).hexdigest()


def cache_response(timeout=300, key_prefix='view'):
    """
    Decorator to cache route responses
    
    Usage:
        @app.route('/api/data')
        @cache_response(timeout=600, key_prefix='api_data')
        def get_data():
            return jsonify({'data': expensive_query()})
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            # Generate cache key
            cache_key = f"{key_prefix}:{f.__name__}:{make_cache_key(*args, **kwargs)}"
            
            # Try to get from cache
            cached_result = cache.get(cache_key)
            if cached_result is not None:
                return cached_result
            
            # Execute function and cache result
            result = f(*args, **kwargs)
            cache.set(cache_key, result, timeout=timeout)
            return result
        
        return decorated_function
    return decorator


def invalidate_cache(key_pattern):
    """
    Invalidate cache entries matching pattern
    
    Usage:
        invalidate_cache('api_projects:*')
    """
    try:
        cache.delete_memoized(key_pattern)
        return True
    except Exception:
        return False


def clear_all_cache():
    """Clear entire cache"""
    try:
        cache.clear()
        return True
    except Exception:
        return False


# Cache statistics
class CacheStats:
    """Track cache performance"""
    
    def __init__(self):
        self.hits = 0
        self.misses = 0
        self.sets = 0
    
    def hit(self):
        self.hits += 1
    
    def miss(self):
        self.misses += 1
    
    def set(self):
        self.sets += 1
    
    def get_hit_rate(self):
        total = self.hits + self.misses
        return (self.hits / total * 100) if total > 0 else 0
    
    def to_dict(self):
        return {
            'hits': self.hits,
            'misses': self.misses,
            'sets': self.sets,
            'hit_rate': f"{self.get_hit_rate():.2f}%"
        }


cache_stats = CacheStats()


# Predefined cache configurations
CACHE_CONFIGS = {
    'simple': {
        'CACHE_TYPE': 'SimpleCache',
        'CACHE_DEFAULT_TIMEOUT': 300
    },
    'redis': {
        'CACHE_TYPE': 'RedisCache',
        'CACHE_REDIS_HOST': 'localhost',
        'CACHE_REDIS_PORT': 6379,
        'CACHE_REDIS_DB': 0,
        'CACHE_DEFAULT_TIMEOUT': 300
    },
    'memcached': {
        'CACHE_TYPE': 'MemcachedCache',
        'CACHE_MEMCACHED_SERVERS': ['127.0.0.1:11211'],
        'CACHE_DEFAULT_TIMEOUT': 300
    },
    'filesystem': {
        'CACHE_TYPE': 'FileSystemCache',
        'CACHE_DIR': './cache',
        'CACHE_DEFAULT_TIMEOUT': 300
    }
}


def get_cache_config(cache_type='simple'):
    """Get cache configuration by type"""
    return CACHE_CONFIGS.get(cache_type, CACHE_CONFIGS['simple'])
