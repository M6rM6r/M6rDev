python
import os
import shutil
from datetime import datetime
from app import app, db

def create_backup():
    """Create database and file backup"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_dir = f'backups/backup_{timestamp}'
    os.makedirs(backup_dir, exist_ok=True)
    
    # Database backup
    db_file = 'portfolio.db'
    if os.path.exists(db_file):
        shutil.copy2(db_file, f'{backup_dir}/portfolio.db')
    
    # Config backup
    shutil.copy2('.env', f'{backup_dir}/.env')
    
    # Code backup
    shutil.copytree('templates', f'{backup_dir}/templates')
    shutil.copytree('static', f'{backup_dir}/static')
    
    print(f"Backup created: {backup_dir}")
    return backup_dir

if __name__ == '__main__':
    with app.app_context():
        create_backup()
