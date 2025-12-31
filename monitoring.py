"""
Performance monitoring and metrics for M6r Portfolio
Track response times, memory usage, and system health
"""
import time
import psutil
import logging
from datetime import datetime, timedelta
from functools import wraps
from flask import request, g
from collections import defaultdict, deque

logger = logging.getLogger(__name__)


class PerformanceMonitor:
    """Monitor application performance"""
    
    def __init__(self, max_samples=1000):
        self.request_times = deque(maxlen=max_samples)
        self.endpoint_times = defaultdict(lambda: deque(maxlen=100))
        self.error_count = defaultdict(int)
        self.request_count = 0
        self.slow_queries = deque(maxlen=100)
    
    def record_request(self, endpoint, duration, status_code):
        """Record request metrics"""
        self.request_count += 1
        self.request_times.append(duration)
        self.endpoint_times[endpoint].append(duration)
        
        if status_code >= 400:
            self.error_count[status_code] += 1
        
        # Track slow requests (> 1 second)
        if duration > 1.0:
            self.slow_queries.append({
                'endpoint': endpoint,
                'duration': duration,
                'timestamp': datetime.utcnow(),
                'status_code': status_code
            })
    
    def get_metrics(self):
        """Get performance metrics"""
        if not self.request_times:
            return {}
        
        request_times_list = list(self.request_times)
        
        return {
            'total_requests': self.request_count,
            'avg_response_time': sum(request_times_list) / len(request_times_list),
            'min_response_time': min(request_times_list),
            'max_response_time': max(request_times_list),
            'p95_response_time': self._percentile(request_times_list, 95),
            'p99_response_time': self._percentile(request_times_list, 99),
            'error_count': sum(self.error_count.values()),
            'errors_by_code': dict(self.error_count),
            'slow_query_count': len(self.slow_queries)
        }
    
    def get_endpoint_metrics(self, endpoint):
        """Get metrics for specific endpoint"""
        times = list(self.endpoint_times[endpoint])
        
        if not times:
            return None
        
        return {
            'endpoint': endpoint,
            'request_count': len(times),
            'avg_response_time': sum(times) / len(times),
            'min_response_time': min(times),
            'max_response_time': max(times),
            'p95_response_time': self._percentile(times, 95)
        }
    
    def get_slow_queries(self, limit=10):
        """Get slowest queries"""
        return list(self.slow_queries)[-limit:]
    
    def _percentile(self, data, percentile):
        """Calculate percentile"""
        sorted_data = sorted(data)
        index = int(len(sorted_data) * percentile / 100)
        return sorted_data[min(index, len(sorted_data) - 1)]
    
    def reset(self):
        """Reset metrics"""
        self.request_times.clear()
        self.endpoint_times.clear()
        self.error_count.clear()
        self.request_count = 0
        self.slow_queries.clear()


performance_monitor = PerformanceMonitor()


def monitor_performance(f):
    """
    Decorator to monitor function performance
    
    Usage:
        @app.route('/api/data')
        @monitor_performance
        def get_data():
            return jsonify({'data': 'value'})
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = time.time()
        
        try:
            result = f(*args, **kwargs)
            status_code = getattr(result, 'status_code', 200)
        except Exception as e:
            status_code = 500
            raise e
        finally:
            duration = time.time() - start_time
            endpoint = request.endpoint or 'unknown'
            performance_monitor.record_request(endpoint, duration, status_code)
        
        return result
    
    return decorated_function


class SystemMonitor:
    """Monitor system resources"""
    
    @staticmethod
    def get_cpu_usage():
        """Get CPU usage percentage"""
        return psutil.cpu_percent(interval=1)
    
    @staticmethod
    def get_memory_usage():
        """Get memory usage"""
        memory = psutil.virtual_memory()
        return {
            'total': memory.total,
            'available': memory.available,
            'used': memory.used,
            'percent': memory.percent
        }
    
    @staticmethod
    def get_disk_usage():
        """Get disk usage"""
        disk = psutil.disk_usage('/')
        return {
            'total': disk.total,
            'used': disk.used,
            'free': disk.free,
            'percent': disk.percent
        }
    
    @staticmethod
    def get_process_info():
        """Get current process information"""
        process = psutil.Process()
        
        with process.oneshot():
            return {
                'pid': process.pid,
                'memory_mb': process.memory_info().rss / 1024 / 1024,
                'cpu_percent': process.cpu_percent(interval=0.1),
                'threads': process.num_threads(),
                'open_files': len(process.open_files()),
                'connections': len(process.connections())
            }
    
    @staticmethod
    def get_all_metrics():
        """Get all system metrics"""
        return {
            'cpu': SystemMonitor.get_cpu_usage(),
            'memory': SystemMonitor.get_memory_usage(),
            'disk': SystemMonitor.get_disk_usage(),
            'process': SystemMonitor.get_process_info(),
            'timestamp': datetime.utcnow().isoformat()
        }


system_monitor = SystemMonitor()


class HealthChecker:
    """Application health checker"""
    
    def __init__(self):
        self.checks = {}
    
    def register_check(self, name, check_func):
        """
        Register health check
        
        Args:
            name: Check name
            check_func: Function that returns (healthy: bool, message: str)
        """
        self.checks[name] = check_func
    
    def run_checks(self):
        """Run all health checks"""
        results = {}
        overall_healthy = True
        
        for name, check_func in self.checks.items():
            try:
                healthy, message = check_func()
                results[name] = {
                    'healthy': healthy,
                    'message': message
                }
                
                if not healthy:
                    overall_healthy = False
                    
            except Exception as e:
                results[name] = {
                    'healthy': False,
                    'message': f'Check failed: {str(e)}'
                }
                overall_healthy = False
        
        return {
            'healthy': overall_healthy,
            'checks': results,
            'timestamp': datetime.utcnow().isoformat()
        }


health_checker = HealthChecker()


# Built-in health checks
def check_database():
    """Check database connectivity"""
    try:
        from models import db
        # Simple query to check connection
        db.session.execute('SELECT 1')
        return True, "Database is accessible"
    except Exception as e:
        return False, f"Database error: {str(e)}"


def check_memory():
    """Check memory usage"""
    memory = psutil.virtual_memory()
    if memory.percent > 90:
        return False, f"Memory usage critical: {memory.percent}%"
    elif memory.percent > 80:
        return True, f"Memory usage high: {memory.percent}%"
    return True, f"Memory usage normal: {memory.percent}%"


def check_disk():
    """Check disk space"""
    disk = psutil.disk_usage('/')
    if disk.percent > 90:
        return False, f"Disk space critical: {disk.percent}%"
    elif disk.percent > 80:
        return True, f"Disk space high: {disk.percent}%"
    return True, f"Disk space normal: {disk.percent}%"


# Register built-in checks
health_checker.register_check('database', check_database)
health_checker.register_check('memory', check_memory)
health_checker.register_check('disk', check_disk)


class MetricsCollector:
    """Collect and aggregate metrics over time"""
    
    def __init__(self, retention_minutes=60):
        self.retention = timedelta(minutes=retention_minutes)
        self.metrics = defaultdict(list)
    
    def record(self, metric_name, value, tags=None):
        """Record a metric"""
        self.metrics[metric_name].append({
            'value': value,
            'timestamp': datetime.utcnow(),
            'tags': tags or {}
        })
        
        # Clean old metrics
        self._cleanup(metric_name)
    
    def _cleanup(self, metric_name):
        """Remove old metrics"""
        cutoff = datetime.utcnow() - self.retention
        self.metrics[metric_name] = [
            m for m in self.metrics[metric_name]
            if m['timestamp'] > cutoff
        ]
    
    def get_metric(self, metric_name, aggregation='avg'):
        """
        Get aggregated metric
        
        Args:
            metric_name: Name of metric
            aggregation: Type of aggregation (avg, sum, min, max, count)
        """
        values = [m['value'] for m in self.metrics[metric_name]]
        
        if not values:
            return None
        
        if aggregation == 'avg':
            return sum(values) / len(values)
        elif aggregation == 'sum':
            return sum(values)
        elif aggregation == 'min':
            return min(values)
        elif aggregation == 'max':
            return max(values)
        elif aggregation == 'count':
            return len(values)
        
        return None
    
    def get_all_metrics(self):
        """Get all metrics"""
        return {
            name: {
                'count': len(values),
                'avg': sum(m['value'] for m in values) / len(values) if values else 0,
                'min': min(m['value'] for m in values) if values else 0,
                'max': max(m['value'] for m in values) if values else 0
            }
            for name, values in self.metrics.items()
        }


metrics_collector = MetricsCollector()


# Middleware for automatic performance tracking
def performance_middleware(app):
    """Add performance tracking to all requests"""
    
    @app.before_request
    def before_request():
        g.start_time = time.time()
    
    @app.after_request
    def after_request(response):
        if hasattr(g, 'start_time'):
            duration = time.time() - g.start_time
            endpoint = request.endpoint or 'unknown'
            status_code = response.status_code
            
            performance_monitor.record_request(endpoint, duration, status_code)
            metrics_collector.record('request_duration', duration, {
                'endpoint': endpoint,
                'status': status_code
            })
        
        return response
    
    return app
