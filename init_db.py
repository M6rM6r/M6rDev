"""
Database initialization and management script
"""
import sys
import os
from app import app
from models import db, init_db, seed_database

def create_database():
    """Create database tables"""
    print("Creating database tables...")
    init_db(app)
    print("✓ Database tables created successfully!")

def seed_data():
    """Seed database with initial data"""
    print("Seeding database...")
    seed_database(app)
    print("✓ Database seeded successfully!")

def reset_database():
    """Drop all tables and recreate"""
    print("WARNING: This will delete all data!")
    confirm = input("Type 'yes' to confirm: ")
    
    if confirm.lower() == 'yes':
        print("Dropping all tables...")
        with app.app_context():
            db.drop_all()
            print("✓ Tables dropped")
        
        create_database()
        seed_data()
        print("✓ Database reset complete!")
    else:
        print("Operation cancelled")

def backup_database():
    """Backup database to file"""
    import shutil
    from datetime import datetime
    
    db_file = 'portfolio.db'
    if not os.path.exists(db_file):
        print("Database file not found!")
        return
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f'portfolio_backup_{timestamp}.db'
    
    shutil.copy2(db_file, backup_file)
    print(f"✓ Database backed up to {backup_file}")

def main():
    """Main CLI"""
    if len(sys.argv) < 2:
        print("Usage: python init_db.py [create|seed|reset|backup]")
        print("\nCommands:")
        print("  create  - Create database tables")
        print("  seed    - Seed database with initial data")
        print("  reset   - Drop and recreate all tables")
        print("  backup  - Backup database to file")
        return
    
    command = sys.argv[1].lower()
    
    if command == 'create':
        create_database()
    elif command == 'seed':
        seed_data()
    elif command == 'reset':
        reset_database()
    elif command == 'backup':
        backup_database()
    else:
        print(f"Unknown command: {command}")
        print("Use: create, seed, reset, or backup")

if __name__ == '__main__':
    main()
