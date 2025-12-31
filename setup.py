#!/usr/bin/env python
"""
Setup script for M6r Portfolio
Handles installation and configuration
"""
import os
import sys
import subprocess


def run_command(command, description):
    """Run a shell command with error handling"""
    print(f"\n{description}...")
    try:
        subprocess.run(command, shell=True, check=True)
        print(f"✓ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error: {description} failed")
        print(f"  {str(e)}")
        return False


def create_env_file():
    """Create .env file from example if it doesn't exist"""
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            print("\nCreating .env file from template...")
            with open('.env.example', 'r') as source:
                content = source.read()
            
            with open('.env', 'w') as target:
                target.write(content)
            
            print("✓ .env file created")
            print("  ⚠ Please update .env with your actual configuration")
        else:
            print("✗ .env.example not found")
    else:
        print("✓ .env file already exists")


def check_python_version():
    """Check Python version"""
    print("\nChecking Python version...")
    version = sys.version_info
    
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"✗ Python 3.8+ required, found {version.major}.{version.minor}")
        return False


def install_dependencies():
    """Install Python dependencies"""
    print("\nInstalling dependencies...")
    
    # Upgrade pip
    run_command(
        f"{sys.executable} -m pip install --upgrade pip",
        "Upgrading pip"
    )
    
    # Install requirements
    if os.path.exists('requirements.txt'):
        return run_command(
            f"{sys.executable} -m pip install -r requirements.txt",
            "Installing packages"
        )
    else:
        print("✗ requirements.txt not found")
        return False


def setup_database():
    """Setup database"""
    print("\nSetting up database...")
    
    if run_command(
        f"{sys.executable} init_db.py create",
        "Creating database tables"
    ):
        return run_command(
            f"{sys.executable} init_db.py seed",
            "Seeding database with initial data"
        )
    
    return False


def run_tests():
    """Run unit tests"""
    print("\nRunning tests...")
    return run_command(
        f"{sys.executable} -m pytest test_app.py -v",
        "Running test suite"
    )


def check_code_quality():
    """Check code quality with flake8"""
    print("\nChecking code quality...")
    return run_command(
        f"{sys.executable} -m flake8 app.py --max-line-length=79",
        "Running flake8 linter"
    )


def main():
    """Main setup process"""
    print("=" * 60)
    print("M6r Portfolio - Setup Script")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Install dependencies
    if not install_dependencies():
        print("\n✗ Setup failed during dependency installation")
        sys.exit(1)
    
    # Setup database
    if not setup_database():
        print("\n✗ Setup failed during database initialization")
        sys.exit(1)
    
    # Run tests
    print("\nRunning tests (optional)...")
    run_tests()
    
    # Check code quality
    print("\nChecking code quality (optional)...")
    check_code_quality()
    
    print("\n" + "=" * 60)
    print("✓ Setup Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Update .env file with your configuration")
    print("2. Run: python app.py")
    print("3. Visit: http://localhost:5000")
    print("\nFor production deployment:")
    print("- Use gunicorn: gunicorn -w 4 app:app")
    print("- Configure environment variables")
    print("- Set up SSL/TLS")
    print("=" * 60)


if __name__ == '__main__':
    main()
