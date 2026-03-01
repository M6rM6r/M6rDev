python
import time

import psutil

from app import app, db
from models import Analytics


def get_system_stats():
    """Get system performance stats"""
    return {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory_percent": psutil.virtual_memory().percent,
        "disk_percent": psutil.disk_usage("/").percent,
        "timestamp": time.time(),
    }


def log_performance():
    """Log performance metrics"""
    with app.app_context():
        stats = get_system_stats()
        # Store in database or send to monitoring service
        print(f"Performance: CPU {stats['cpu_percent']}%, Memory {stats['memory_percent']}%")


def get_page_views():
    """Get page view analytics"""
    with app.app_context():
        today_views = Analytics.query.filter(
            Analytics.timestamp >= datetime.now().replace(hour=0, minute=0, second=0)
        ).count()
        return today_views


# Run monitoring every 5 minutes
if __name__ == "__main__":
    while True:
        log_performance()
        time.sleep(300)
