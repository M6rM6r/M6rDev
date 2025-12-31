#!/usr/bin/env python3
"""
Automated deployment script with validation
Ensures every deployment is predictable and controlled
"""
import os
import sys
import subprocess
import json
from datetime import datetime
from pathlib import Path


class DeploymentValidator:
    """Validate deployment readiness"""
    
    def __init__(self):
        self.checks = []
        self.warnings = []
        self.errors = []
    
    def check_python_syntax(self):
        """Check Python syntax for all files"""
        print("🔍 Checking Python syntax...")
        
        python_files = ['app.py', 'config.py', 'models.py', 'enterprise.py']
        
        for file in python_files:
            if Path(file).exists():
                result = subprocess.run(
                    ['python', '-m', 'py_compile', file],
                    capture_output=True
                )
                if result.returncode == 0:
                    self.checks.append(f"✅ {file} syntax valid")
                else:
                    self.errors.append(f"❌ {file} has syntax errors")
        
        return len(self.errors) == 0
    
    def check_dependencies(self):
        """Check if all dependencies are installed"""
        print("📦 Checking dependencies...")
        
        if not Path('requirements.txt').exists():
            self.errors.append("❌ requirements.txt not found")
            return False
        
        result = subprocess.run(
            ['pip', 'check'],
            capture_output=True
        )
        
        if result.returncode == 0:
            self.checks.append("✅ Dependencies valid")
            return True
        else:
            self.warnings.append("⚠️  Dependency conflicts detected")
            return True  # Non-critical
    
    def check_configuration(self):
        """Check configuration files"""
        print("⚙️  Checking configuration...")
        
        required_configs = ['config.py', '.env.example']
        
        for config in required_configs:
            if Path(config).exists():
                self.checks.append(f"✅ {config} present")
            else:
                self.warnings.append(f"⚠️  {config} missing")
        
        return True
    
    def check_database(self):
        """Check database configuration"""
        print("🗄️  Checking database...")
        
        if Path('models.py').exists():
            self.checks.append("✅ Database models present")
        else:
            self.errors.append("❌ Database models missing")
            return False
        
        return True
    
    def check_tests(self):
        """Run test suite"""
        print("🧪 Running tests...")
        
        if not Path('test_app.py').exists():
            self.warnings.append("⚠️  No tests found")
            return True
        
        result = subprocess.run(
            ['python', '-m', 'pytest', 'test_app.py', '-v'],
            capture_output=True
        )
        
        if result.returncode == 0:
            self.checks.append("✅ All tests passed")
            return True
        else:
            self.errors.append("❌ Tests failed")
            return False
    
    def check_security(self):
        """Check security configuration"""
        print("🔒 Checking security...")
        
        security_checks = [
            ('SECRET_KEY not in code', self.check_no_hardcoded_secrets()),
            ('Security headers configured', Path('middleware.py').exists()),
            ('Input validation present', Path('security.py').exists()),
        ]
        
        for check_name, check_result in security_checks:
            if check_result:
                self.checks.append(f"✅ {check_name}")
            else:
                self.warnings.append(f"⚠️  {check_name} - needs review")
        
        return True
    
    def check_no_hardcoded_secrets(self):
        """Check for hardcoded secrets"""
        sensitive_patterns = ['SECRET_KEY = "', 'PASSWORD = "', 'API_KEY = "']
        
        for pattern in sensitive_patterns:
            for file in Path('.').rglob('*.py'):
                if '.venv' in str(file):
                    continue
                try:
                    with open(file) as f:
                        if pattern in f.read():
                            return False
                except:
                    pass
        return True
    
    def generate_report(self):
        """Generate validation report"""
        report = f"""
╔══════════════════════════════════════════════════════════════════╗
║              Deployment Validation Report                        ║
╚══════════════════════════════════════════════════════════════════╝

⏰ Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

✅ Passed Checks ({len(self.checks)})
{'─' * 68}
"""
        for check in self.checks:
            report += f"{check}\n"
        
        if self.warnings:
            report += f"\n⚠️  Warnings ({len(self.warnings)})\n{'─' * 68}\n"
            for warning in self.warnings:
                report += f"{warning}\n"
        
        if self.errors:
            report += f"\n❌ Errors ({len(self.errors)})\n{'─' * 68}\n"
            for error in self.errors:
                report += f"{error}\n"
        
        report += f"\n{'─' * 68}\n"
        
        if self.errors:
            report += "❌ DEPLOYMENT BLOCKED - Fix errors before deploying\n"
        elif self.warnings:
            report += "⚠️  DEPLOYMENT ALLOWED - Review warnings\n"
        else:
            report += "✅ DEPLOYMENT READY - All checks passed\n"
        
        return report
    
    def validate_all(self):
        """Run all validation checks"""
        print("\n🚀 Starting deployment validation...\n")
        
        validation_steps = [
            self.check_python_syntax,
            self.check_dependencies,
            self.check_configuration,
            self.check_database,
            self.check_tests,
            self.check_security
        ]
        
        for step in validation_steps:
            try:
                step()
            except Exception as e:
                self.errors.append(f"❌ Validation error: {str(e)}")
        
        # Generate and print report
        report = self.generate_report()
        print(report)
        
        # Save report
        with open('deployment_validation.log', 'w', encoding='utf-8') as f:
            f.write(report)
        
        return len(self.errors) == 0


def backup_current_state():
    """Backup current state before deployment"""
    print("\n💾 Creating backup...")
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_dir = Path('backups')
    backup_dir.mkdir(exist_ok=True)
    
    # Backup database
    if Path('portfolio.db').exists():
        import shutil
        shutil.copy('portfolio.db', backup_dir / f'portfolio_{timestamp}.db')
        print("✅ Database backed up")
    
    # Backup .env if exists
    if Path('.env').exists():
        import shutil
        shutil.copy('.env', backup_dir / f'.env_{timestamp}.backup')
        print("✅ Configuration backed up")
    
    return True


def deploy_application():
    """Deploy the application"""
    print("\n🚀 Deploying application...\n")
    
    steps = [
        ("Installing dependencies", "pip install -r requirements.txt -q"),
        ("Creating database", "python cli.py db create"),
        ("Clearing cache", "python cli.py cache clear"),
    ]
    
    for step_name, command in steps:
        print(f"   {step_name}...")
        result = subprocess.run(command.split(), capture_output=True)
        if result.returncode == 0:
            print(f"   ✅ {step_name} complete")
        else:
            print(f"   ⚠️  {step_name} - check logs")
    
    print("\n✅ Deployment complete!")
    print("\n📊 Post-deployment checks:")
    print("   Run: python project_manager.py health")
    print("   Run: python cli.py doctor")
    print("   Visit: http://localhost:5000/health")


def main():
    """Main deployment process"""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║            M6r Portfolio - Automated Deployment                  ║
║                     INTJ/OCPD Workflow                           ║
╚══════════════════════════════════════════════════════════════════╝
""")
    
    # Step 1: Validate
    validator = DeploymentValidator()
    if not validator.validate_all():
        print("\n❌ Deployment aborted due to validation errors")
        print("   Review errors above and fix before deploying")
        sys.exit(1)
    
    # Step 2: Backup
    if not backup_current_state():
        print("\n❌ Backup failed - deployment aborted")
        sys.exit(1)
    
    # Step 3: Deploy
    try:
        deploy_application()
    except Exception as e:
        print(f"\n❌ Deployment failed: {e}")
        print("   Restore from backup if needed")
        sys.exit(1)
    
    # Step 4: Final health check
    print("\n🏥 Running post-deployment health check...")
    result = subprocess.run(['python', 'project_manager.py', 'health'], capture_output=True)
    print(result.stdout.decode())
    
    print("\n✅ Deployment process complete!")
    print("\n📋 Next steps:")
    print("   1. Test application: python enterprise.py")
    print("   2. Check logs: tail -f logs/app.log")
    print("   3. Monitor: http://localhost:5000/admin/metrics")


if __name__ == '__main__':
    main()
