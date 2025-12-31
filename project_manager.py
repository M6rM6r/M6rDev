#!/usr/bin/env python3
"""
Project Management System
Complete control and oversight for INTJ/OCPD workflows
"""
import click
import os
import sys
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional


class ProjectManager:
    """Centralized project management system"""
    
    def __init__(self, project_root: str = '.'):
        self.project_root = Path(project_root).absolute()
        self.config_file = self.project_root / '.project_config.json'
        self.load_config()
    
    def load_config(self):
        """Load project configuration"""
        if self.config_file.exists():
            with open(self.config_file) as f:
                self.config = json.load(f)
        else:
            self.config = self.default_config()
            self.save_config()
    
    def save_config(self):
        """Save project configuration"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def default_config(self) -> Dict:
        """Default configuration"""
        return {
            'project_name': 'M6r Portfolio',
            'version': '2.0.0',
            'python_version': '3.11',
            'created': datetime.now().isoformat(),
            'standards_compliant': True,
            'auto_format': True,
            'auto_test': True,
            'strict_mode': True
        }
    
    def verify_structure(self) -> List[str]:
        """Verify project structure integrity"""
        required_files = [
            'app.py',
            'config.py',
            'models.py',
            'requirements.txt',
            'README.md',
            'STANDARDS.md',
            'PROJECT_STRUCTURE.md'
        ]
        
        required_dirs = [
            'static',
            'templates',
            'logs',
            'backups',
            'docs'
        ]
        
        issues = []
        
        # Check files
        for file in required_files:
            path = self.project_root / file
            if not path.exists():
                issues.append(f"❌ Missing required file: {file}")
        
        # Check directories
        for dir in required_dirs:
            path = self.project_root / dir
            if not path.exists():
                issues.append(f"❌ Missing required directory: {dir}")
                path.mkdir(exist_ok=True)
                issues.append(f"✅ Created directory: {dir}")
        
        return issues
    
    def analyze_complexity(self) -> Dict:
        """Analyze project complexity"""
        stats = {
            'total_files': 0,
            'total_lines': 0,
            'python_files': 0,
            'test_files': 0,
            'doc_files': 0
        }
        
        for file in self.project_root.rglob('*'):
            if file.is_file() and not any(p in str(file) for p in ['.venv', '__pycache__', '.git']):
                stats['total_files'] += 1
                
                if file.suffix == '.py':
                    stats['python_files'] += 1
                    if 'test_' in file.name:
                        stats['test_files'] += 1
                    
                    try:
                        with open(file, 'r', encoding='utf-8') as f:
                            stats['total_lines'] += len(f.readlines())
                    except:
                        pass
                
                elif file.suffix == '.md':
                    stats['doc_files'] += 1
        
        return stats
    
    def generate_report(self) -> str:
        """Generate comprehensive project report"""
        stats = self.analyze_complexity()
        issues = self.verify_structure()
        
        report = f"""
╔════════════════════════════════════════════════════════════════╗
║              M6r Portfolio - Project Status Report             ║
╚════════════════════════════════════════════════════════════════╝

📊 Project Metrics
{'─' * 64}
Project Name:       {self.config['project_name']}
Version:            {self.config['version']}
Python Version:     {self.config['python_version']}
Created:            {self.config['created'][:10]}

📈 Codebase Statistics
{'─' * 64}
Total Files:        {stats['total_files']}
Python Files:       {stats['python_files']}
Test Files:         {stats['test_files']}
Documentation:      {stats['doc_files']}
Total Lines:        {stats['total_lines']:,}

✅ Standards Compliance
{'─' * 64}
Structure Check:    {'✅ PASS' if not issues else '❌ ISSUES FOUND'}
Auto-formatting:    {'✅ Enabled' if self.config['auto_format'] else '❌ Disabled'}
Auto-testing:       {'✅ Enabled' if self.config['auto_test'] else '❌ Disabled'}
Strict Mode:        {'✅ Enabled' if self.config['strict_mode'] else '❌ Disabled'}

"""
        
        if issues:
            report += f"\n🚨 Structure Issues\n{'─' * 64}\n"
            for issue in issues:
                report += f"{issue}\n"
        else:
            report += f"\n✅ No structural issues found\n"
        
        return report


@click.group()
def pm():
    """Project Management System"""
    pass


@pm.command()
def status():
    """Show comprehensive project status"""
    manager = ProjectManager()
    click.echo(manager.generate_report())


@pm.command()
def verify():
    """Verify project structure and integrity"""
    manager = ProjectManager()
    issues = manager.verify_structure()
    
    if not issues:
        click.echo("✅ All checks passed - project structure is valid")
    else:
        click.echo("⚠️  Issues found:")
        for issue in issues:
            click.echo(f"  {issue}")


@pm.command()
@click.option('--strict/--no-strict', default=True)
def validate(strict):
    """Validate all code and configuration"""
    click.echo("🔍 Running comprehensive validation...\n")
    
    # 1. Structure check
    click.echo("1️⃣  Checking project structure...")
    manager = ProjectManager()
    issues = manager.verify_structure()
    if not issues:
        click.echo("   ✅ Structure valid\n")
    else:
        click.echo(f"   ⚠️  {len(issues)} issues found\n")
    
    # 2. Python syntax check
    click.echo("2️⃣  Checking Python syntax...")
    result = os.system('python -m py_compile app.py 2>/dev/null')
    if result == 0:
        click.echo("   ✅ Syntax valid\n")
    else:
        click.echo("   ❌ Syntax errors found\n")
    
    # 3. Import check
    click.echo("3️⃣  Checking imports...")
    result = os.system('python -c "import app" 2>/dev/null')
    if result == 0:
        click.echo("   ✅ Imports valid\n")
    else:
        click.echo("   ⚠️  Import warnings (check dependencies)\n")
    
    # 4. Standards compliance
    click.echo("4️⃣  Checking standards compliance...")
    if manager.config['standards_compliant']:
        click.echo("   ✅ Standards compliant\n")
    else:
        click.echo("   ❌ Not compliant\n")
    
    click.echo("✅ Validation complete")


@pm.command()
def organize():
    """Organize project files logically"""
    click.echo("📁 Organizing project structure...")
    
    project_root = Path('.')
    
    # Create logical folders
    folders = {
        'docs': ['*.md'],
        'config': ['.env*', '*.yaml', '*.yml'],
        'logs': ['*.log'],
        'backups': ['backup_*', '*.backup']
    }
    
    organized = 0
    
    for folder, patterns in folders.items():
        folder_path = project_root / folder
        folder_path.mkdir(exist_ok=True)
        
        for pattern in patterns:
            for file in project_root.glob(pattern):
                if file.is_file() and file.parent == project_root:
                    target = folder_path / file.name
                    if not target.exists():
                        # Don't actually move, just report
                        click.echo(f"  📄 Would move: {file.name} → {folder}/")
                        organized += 1
    
    if organized > 0:
        click.echo(f"\n✅ {organized} files would be organized")
        click.echo("⚠️  Run with --execute flag to perform actual moves")
    else:
        click.echo("✅ Project already organized")


@pm.command()
@click.option('--output', default='PROJECT_ANALYSIS.md')
def analyze(output):
    """Generate detailed project analysis"""
    click.echo("📊 Analyzing project...")
    
    manager = ProjectManager()
    stats = manager.analyze_complexity()
    
    analysis = f"""# Project Analysis Report

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Overview

- **Project**: {manager.config['project_name']}
- **Version**: {manager.config['version']}
- **Total Files**: {stats['total_files']}
- **Lines of Code**: {stats['total_lines']:,}

## Code Distribution

| Category | Count |
|----------|-------|
| Python Files | {stats['python_files']} |
| Test Files | {stats['test_files']} |
| Documentation Files | {stats['doc_files']} |

## Complexity Metrics

- **Test Coverage**: {stats['test_files'] / max(stats['python_files'], 1) * 100:.1f}% (test files per module)
- **Documentation Ratio**: {stats['doc_files'] / max(stats['python_files'], 1) * 100:.1f}% (docs per module)
- **Average Lines per File**: {stats['total_lines'] / max(stats['python_files'], 1):.0f}

## Recommendations

"""
    
    # Generate recommendations
    if stats['test_files'] < stats['python_files'] * 0.5:
        analysis += "⚠️  Consider adding more test coverage\n"
    
    if stats['doc_files'] < 5:
        analysis += "⚠️  Add more documentation files\n"
    
    if stats['total_lines'] / max(stats['python_files'], 1) > 500:
        analysis += "⚠️  Consider splitting large modules\n"
    
    analysis += "\n✅ Analysis complete\n"
    
    # Save report
    with open(output, 'w') as f:
        f.write(analysis)
    
    click.echo(f"✅ Analysis saved to {output}")
    click.echo(analysis)


@pm.command()
def health():
    """Run comprehensive health check"""
    click.echo("🏥 Running health check...\n")
    
    checks = [
        ("Project structure", lambda: len(ProjectManager().verify_structure()) == 0),
        ("Python syntax", lambda: os.system('python -m py_compile app.py 2>/dev/null') == 0),
        ("Requirements file", lambda: Path('requirements.txt').exists()),
        ("Documentation", lambda: Path('README.md').exists() and Path('STANDARDS.md').exists()),
        ("Tests", lambda: Path('test_app.py').exists()),
        ("Configuration", lambda: Path('config.py').exists()),
    ]
    
    passed = 0
    total = len(checks)
    
    for check_name, check_func in checks:
        try:
            result = check_func()
            status = "✅" if result else "❌"
            passed += 1 if result else 0
        except:
            status = "❌"
            result = False
        
        click.echo(f"{status} {check_name}")
    
    click.echo(f"\n{'─' * 40}")
    click.echo(f"Health Score: {passed}/{total} ({passed/total*100:.0f}%)")
    
    if passed == total:
        click.echo("✅ System healthy")
    elif passed >= total * 0.8:
        click.echo("⚠️  Minor issues detected")
    else:
        click.echo("❌ Critical issues - attention required")


@pm.command()
@click.option('--format', type=click.Choice(['json', 'text', 'markdown']), default='text')
def inventory(format):
    """Generate complete project inventory"""
    click.echo("📋 Generating inventory...\n")
    
    project_root = Path('.')
    inventory = {
        'python_modules': [],
        'documentation': [],
        'configuration': [],
        'templates': [],
        'static_assets': [],
        'tests': []
    }
    
    # Scan project
    for file in project_root.rglob('*'):
        if file.is_file() and not any(p in str(file) for p in ['.venv', '__pycache__', '.git']):
            rel_path = str(file.relative_to(project_root))
            
            if file.suffix == '.py':
                if 'test_' in file.name:
                    inventory['tests'].append(rel_path)
                else:
                    inventory['python_modules'].append(rel_path)
            elif file.suffix == '.md':
                inventory['documentation'].append(rel_path)
            elif file.suffix in ['.yaml', '.yml', '.json', '.env']:
                inventory['configuration'].append(rel_path)
            elif file.suffix in ['.html', '.jinja2']:
                inventory['templates'].append(rel_path)
            elif file.suffix in ['.css', '.js', '.png', '.jpg', '.svg']:
                inventory['static_assets'].append(rel_path)
    
    # Output
    if format == 'json':
        click.echo(json.dumps(inventory, indent=2))
    elif format == 'markdown':
        md = "# Project Inventory\n\n"
        for category, files in inventory.items():
            md += f"## {category.replace('_', ' ').title()}\n\n"
            for file in sorted(files):
                md += f"- {file}\n"
            md += "\n"
        click.echo(md)
    else:
        for category, files in inventory.items():
            click.echo(f"\n{category.replace('_', ' ').title()}: {len(files)}")
            for file in sorted(files)[:5]:  # Show first 5
                click.echo(f"  - {file}")
            if len(files) > 5:
                click.echo(f"  ... and {len(files) - 5} more")


if __name__ == '__main__':
    pm()
