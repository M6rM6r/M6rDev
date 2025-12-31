"""
Automation scripts for M6r Portfolio
Background tasks, scheduled jobs, and maintenance
"""
import schedule
import time
import logging
from datetime import datetime, timedelta
from threading import Thread
import subprocess

logger = logging.getLogger(__name__)


class BackgroundTaskRunner:
    """Run background tasks"""
    
    def __init__(self):
        self.tasks = []
        self.running = False
        self.thread = None
    
    def add_task(self, func, interval_seconds, name=None):
        """
        Add background task
        
        Args:
            func: Function to execute
            interval_seconds: Interval in seconds
            name: Task name (optional)
        """
        task = {
            'func': func,
            'interval': interval_seconds,
            'name': name or func.__name__,
            'last_run': None,
            'next_run': datetime.utcnow()
        }
        self.tasks.append(task)
        logger.info(f"Added background task: {task['name']}")
    
    def start(self):
        """Start background task runner"""
        if self.running:
            return
        
        self.running = True
        self.thread = Thread(target=self._run)
        self.thread.daemon = True
        self.thread.start()
        logger.info("Background task runner started")
    
    def stop(self):
        """Stop background task runner"""
        self.running = False
        if self.thread:
            self.thread.join()
        logger.info("Background task runner stopped")
    
    def _run(self):
        """Main task loop"""
        while self.running:
            now = datetime.utcnow()
            
            for task in self.tasks:
                if now >= task['next_run']:
                    try:
                        logger.info(f"Running task: {task['name']}")
                        task['func']()
                        task['last_run'] = now
                        task['next_run'] = now + timedelta(seconds=task['interval'])
                    except Exception as e:
                        logger.error(f"Task error: {task['name']} - {str(e)}")
            
            time.sleep(1)


task_runner = BackgroundTaskRunner()


class ScheduledJobs:
    """Scheduled maintenance jobs"""
    
    @staticmethod
    def cleanup_old_analytics():
        """Delete analytics data older than 90 days"""
        from models import db, Analytics
        
        cutoff = datetime.utcnow() - timedelta(days=90)
        deleted = Analytics.query.filter(
            Analytics.timestamp < cutoff
        ).delete()
        
        db.session.commit()
        logger.info(f"Cleaned up {deleted} old analytics records")
    
    @staticmethod
    def backup_database():
        """Backup database"""
        from models import db
        
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
        backup_file = f"backups/backup_{timestamp}.sql"
        
        try:
            # For SQLite
            import shutil
            shutil.copy('portfolio.db', backup_file)
            logger.info(f"Database backed up to {backup_file}")
        except Exception as e:
            logger.error(f"Backup failed: {str(e)}")
    
    @staticmethod
    def send_digest_email():
        """Send daily digest email"""
        from models import Contact, Newsletter
        from email_service import mail
        from flask_mail import Message
        
        # Get today's stats
        today = datetime.utcnow().date()
        new_contacts = Contact.query.filter(
            Contact.created_at >= today
        ).count()
        
        new_subscribers = Newsletter.query.filter(
            Newsletter.created_at >= today
        ).count()
        
        # Send email
        try:
            msg = Message(
                subject=f"Daily Digest - {today}",
                recipients=['admin@example.com'],
                body=f"""
                Daily Portfolio Digest
                
                New Contacts: {new_contacts}
                New Subscribers: {new_subscribers}
                
                Visit the admin panel for more details.
                """
            )
            mail.send(msg)
            logger.info("Daily digest sent")
        except Exception as e:
            logger.error(f"Failed to send digest: {str(e)}")
    
    @staticmethod
    def update_cache():
        """Update cached data"""
        from cache import cache_manager
        
        # Clear old cache
        cache_manager.clear()
        
        # Warm up important caches
        from models import Project
        projects = Project.query.all()
        cache_manager.set('projects', [p.to_dict() for p in projects], timeout=3600)
        
        logger.info("Cache updated")
    
    @staticmethod
    def check_health():
        """Run health checks and alert if needed"""
        from monitoring import health_checker
        
        result = health_checker.run_checks()
        
        if not result['healthy']:
            # Send alert
            unhealthy_checks = [
                name for name, check in result['checks'].items()
                if not check['healthy']
            ]
            
            logger.error(f"Health check failed: {unhealthy_checks}")
            
            # Could send email/webhook here
        else:
            logger.info("Health check passed")
    
    @staticmethod
    def optimize_database():
        """Optimize database (vacuum, analyze)"""
        from models import db
        
        try:
            # For SQLite
            db.session.execute('VACUUM')
            db.session.execute('ANALYZE')
            db.session.commit()
            logger.info("Database optimized")
        except Exception as e:
            logger.error(f"Database optimization failed: {str(e)}")


def setup_scheduled_jobs():
    """Setup all scheduled jobs"""
    
    # Daily cleanup at 2 AM
    schedule.every().day.at("02:00").do(ScheduledJobs.cleanup_old_analytics)
    
    # Backup every 6 hours
    schedule.every(6).hours.do(ScheduledJobs.backup_database)
    
    # Daily digest at 9 AM
    schedule.every().day.at("09:00").do(ScheduledJobs.send_digest_email)
    
    # Update cache every hour
    schedule.every().hour.do(ScheduledJobs.update_cache)
    
    # Health check every 15 minutes
    schedule.every(15).minutes.do(ScheduledJobs.check_health)
    
    # Weekly database optimization (Sunday 3 AM)
    schedule.every().sunday.at("03:00").do(ScheduledJobs.optimize_database)
    
    logger.info("Scheduled jobs configured")


def run_scheduler():
    """Run scheduler in background"""
    setup_scheduled_jobs()
    
    while True:
        schedule.run_pending()
        time.sleep(1)


class AutoBackup:
    """Automatic backup system"""
    
    def __init__(self, backup_dir='backups'):
        self.backup_dir = backup_dir
        import os
        os.makedirs(backup_dir, exist_ok=True)
    
    def backup_database(self):
        """Backup database file"""
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
        backup_file = f"{self.backup_dir}/db_backup_{timestamp}.db"
        
        import shutil
        shutil.copy('portfolio.db', backup_file)
        
        logger.info(f"Database backed up: {backup_file}")
        return backup_file
    
    def backup_files(self, file_paths):
        """Backup specific files"""
        import zipfile
        
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
        zip_file = f"{self.backup_dir}/files_backup_{timestamp}.zip"
        
        with zipfile.ZipFile(zip_file, 'w') as zf:
            for path in file_paths:
                zf.write(path)
        
        logger.info(f"Files backed up: {zip_file}")
        return zip_file
    
    def cleanup_old_backups(self, days=30):
        """Delete backups older than specified days"""
        import os
        cutoff = datetime.utcnow() - timedelta(days=days)
        
        deleted = 0
        for filename in os.listdir(self.backup_dir):
            filepath = os.path.join(self.backup_dir, filename)
            file_time = datetime.fromtimestamp(os.path.getmtime(filepath))
            
            if file_time < cutoff:
                os.remove(filepath)
                deleted += 1
        
        logger.info(f"Cleaned up {deleted} old backups")


class MaintenanceMode:
    """Toggle maintenance mode"""
    
    def __init__(self):
        self.enabled = False
        self.message = "System under maintenance"
    
    def enable(self, message=None):
        """Enable maintenance mode"""
        self.enabled = True
        if message:
            self.message = message
        logger.info("Maintenance mode enabled")
    
    def disable(self):
        """Disable maintenance mode"""
        self.enabled = False
        logger.info("Maintenance mode disabled")
    
    def is_enabled(self):
        """Check if maintenance mode is enabled"""
        return self.enabled
    
    def get_message(self):
        """Get maintenance message"""
        return self.message


maintenance_mode = MaintenanceMode()


def maintenance_required(f):
    """Decorator to check maintenance mode"""
    from flask import jsonify
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if maintenance_mode.is_enabled():
            return jsonify({
                'error': 'Service Unavailable',
                'message': maintenance_mode.get_message()
            }), 503
        
        return f(*args, **kwargs)
    
    return decorated_function


# Deployment automation
class DeploymentHelper:
    """Help with deployments"""
    
    @staticmethod
    def run_migrations():
        """Run database migrations"""
        from models import db
        db.create_all()
        logger.info("Database migrations completed")
    
    @staticmethod
    def seed_database():
        """Seed database with initial data"""
        from models import db, Skill
        
        # Add default skills
        skills = [
            Skill(name='Python', category='backend', level=90),
            Skill(name='Flask', category='backend', level=85),
            Skill(name='JavaScript', category='frontend', level=80),
            Skill(name='SQL', category='database', level=75),
        ]
        
        for skill in skills:
            existing = Skill.query.filter_by(name=skill.name).first()
            if not existing:
                db.session.add(skill)
        
        db.session.commit()
        logger.info("Database seeded")
    
    @staticmethod
    def collect_static():
        """Collect static files"""
        # Copy static files to deployment location
        import shutil
        import os
        
        static_src = 'static'
        static_dest = 'deploy/static'
        
        if os.path.exists(static_dest):
            shutil.rmtree(static_dest)
        
        shutil.copytree(static_src, static_dest)
        logger.info("Static files collected")
    
    @staticmethod
    def run_tests():
        """Run test suite"""
        result = subprocess.run(['pytest', 'test_app.py'], capture_output=True)
        return result.returncode == 0
    
    @staticmethod
    def full_deployment():
        """Run full deployment process"""
        steps = [
            ('Running tests', DeploymentHelper.run_tests),
            ('Running migrations', DeploymentHelper.run_migrations),
            ('Seeding database', DeploymentHelper.seed_database),
            ('Collecting static files', DeploymentHelper.collect_static),
        ]
        
        for step_name, step_func in steps:
            logger.info(f"Deployment: {step_name}")
            try:
                result = step_func()
                if result is False:
                    logger.error(f"Deployment failed at: {step_name}")
                    return False
            except Exception as e:
                logger.error(f"Deployment error: {step_name} - {str(e)}")
                return False
        
        logger.info("Deployment completed successfully")
        return True
