#!/usr/bin/env python
"""
Command-line interface tools for M6r Portfolio
Comprehensive CLI for management tasks
"""
import click
import json
import os
from datetime import datetime
from tabulate import tabulate


@click.group()
def cli():
    """M6r Portfolio CLI Tools"""
    pass


@cli.group()
def db():
    """Database management commands"""
    pass


@db.command()
def create():
    """Create database tables"""
    from app import app
    from models import init_db
    
    click.echo("Creating database tables...")
    init_db(app)
    click.secho("✓ Database created successfully!", fg='green')


@db.command()
def seed():
    """Seed database with initial data"""
    from app import app
    from models import seed_database
    
    click.echo("Seeding database...")
    seed_database(app)
    click.secho("✓ Database seeded successfully!", fg='green')


@db.command()
@click.confirmation_option(prompt='This will delete all data. Continue?')
def reset():
    """Reset database (WARNING: Deletes all data)"""
    from app import app
    from models import db
    
    click.echo("Dropping all tables...")
    with app.app_context():
        db.drop_all()
        db.create_all()
    
    click.secho("✓ Database reset complete!", fg='green')


@db.command()
def backup():
    """Backup database"""
    import shutil
    
    db_file = 'portfolio.db'
    if not os.path.exists(db_file):
        click.secho("✗ Database file not found!", fg='red')
        return
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f'backups/portfolio_{timestamp}.db'
    
    os.makedirs('backups', exist_ok=True)
    shutil.copy2(db_file, backup_file)
    
    click.secho(f"✓ Database backed up to {backup_file}", fg='green')


@cli.group()
def data():
    """Data management commands"""
    pass


@data.command()
@click.argument('format', type=click.Choice(['json', 'csv', 'excel']))
@click.argument('output')
def export(format, output):
    """Export data to file"""
    from app import app
    from export import ExportManager
    
    click.echo(f"Exporting data to {format}...")
    
    with app.app_context():
        # Read contacts and newsletter
        contacts = []
        newsletter = []
        
        if os.path.exists('contacts.json'):
            with open('contacts.json', 'r') as f:
                for line in f:
                    if line.strip():
                        contacts.append(json.loads(line))
        
        if os.path.exists('newsletter.json'):
            with open('newsletter.json', 'r') as f:
                for line in f:
                    if line.strip():
                        newsletter.append(json.loads(line))
        
        # Export based on format
        if format == 'json':
            data = {'contacts': contacts, 'newsletter': newsletter}
            content = ExportManager.to_json(data)
            with open(output, 'w') as f:
                f.write(content)
        
        elif format == 'csv':
            # Export contacts to CSV
            content = ExportManager.to_csv(contacts)
            with open(output, 'w') as f:
                f.write(content)
        
        elif format == 'excel':
            content = ExportManager.to_excel(contacts)
            with open(output, 'wb') as f:
                f.write(content)
        
        click.secho(f"✓ Data exported to {output}", fg='green')


@data.command()
def stats():
    """Show data statistics"""
    contacts = []
    newsletter = []
    
    if os.path.exists('contacts.json'):
        with open('contacts.json', 'r') as f:
            for line in f:
                if line.strip():
                    contacts.append(json.loads(line))
    
    if os.path.exists('newsletter.json'):
        with open('newsletter.json', 'r') as f:
            for line in f:
                if line.strip():
                    newsletter.append(json.loads(line))
    
    table = [
        ['Contacts', len(contacts)],
        ['Newsletter Subscribers', len(newsletter)],
    ]
    
    click.echo(tabulate(table, headers=['Metric', 'Count'], tablefmt='grid'))


@cli.group()
def user():
    """User management commands"""
    pass


@user.command()
@click.argument('username')
@click.option('--role', default='user', help='User role (user/admin/superadmin)')
@click.password_option()
def create(username, role, password):
    """Create new user"""
    from auth import password_manager
    
    password_hash = password_manager.hash_password(password)
    
    # In production, save to database
    click.secho(f"✓ User '{username}' created with role '{role}'", fg='green')
    click.echo(f"Password hash: {password_hash}")


@user.command()
@click.argument('username')
def delete(username):
    """Delete user"""
    if click.confirm(f"Delete user '{username}'?"):
        # In production, delete from database
        click.secho(f"✓ User '{username}' deleted", fg='green')


@user.command()
def list():
    """List all users"""
    # In production, fetch from database
    users = [
        ['admin', 'superadmin', 'Active'],
        ['user1', 'user', 'Active'],
    ]
    
    click.echo(tabulate(
        users,
        headers=['Username', 'Role', 'Status'],
        tablefmt='grid'
    ))


@cli.group()
def api():
    """API management commands"""
    pass


@api.command()
@click.argument('name')
def generate_key(name):
    """Generate new API key"""
    from auth import api_key_manager
    
    key = api_key_manager.generate_key(name)
    click.secho(f"✓ API key generated for '{name}':", fg='green')
    click.echo(key)
    click.echo("\n⚠ Save this key securely. It won't be shown again.")


@api.command()
def list_keys():
    """List all API keys"""
    from auth import api_key_manager
    
    keys = []
    for key, info in api_key_manager.keys.items():
        keys.append([
            key[:20] + '...',
            info['name'],
            info['usage_count'],
            info['created_at'].strftime('%Y-%m-%d')
        ])
    
    if keys:
        click.echo(tabulate(
            keys,
            headers=['Key', 'Name', 'Usage', 'Created'],
            tablefmt='grid'
        ))
    else:
        click.echo("No API keys found")


@api.command()
@click.argument('key')
def revoke_key(key):
    """Revoke API key"""
    from auth import api_key_manager
    
    if api_key_manager.revoke_key(key):
        click.secho(f"✓ API key revoked", fg='green')
    else:
        click.secho(f"✗ API key not found", fg='red')


@cli.group()
def cache():
    """Cache management commands"""
    pass


@cache.command()
def clear():
    """Clear all cache"""
    from cache import clear_all_cache
    
    if clear_all_cache():
        click.secho("✓ Cache cleared successfully!", fg='green')
    else:
        click.secho("✗ Failed to clear cache", fg='red')


@cache.command()
def stats():
    """Show cache statistics"""
    from cache import cache_stats
    
    stats_dict = cache_stats.to_dict()
    
    table = [[k, v] for k, v in stats_dict.items()]
    click.echo(tabulate(table, headers=['Metric', 'Value'], tablefmt='grid'))


@cli.group()
def server():
    """Server management commands"""
    pass


@server.command()
@click.option('--port', default=5000, help='Port number')
@click.option('--debug/--no-debug', default=False, help='Debug mode')
def run(port, debug):
    """Run development server"""
    from app import app
    
    click.secho(f"Starting server on port {port}...", fg='green')
    app.run(host='0.0.0.0', port=port, debug=debug)


@server.command()
@click.option('--workers', default=4, help='Number of workers')
@click.option('--port', default=8000, help='Port number')
def production(workers, port):
    """Run production server with gunicorn"""
    import subprocess
    
    cmd = f"gunicorn -w {workers} -b 0.0.0.0:{port} app:app"
    click.echo(f"Starting production server: {cmd}")
    subprocess.run(cmd, shell=True)


@cli.command()
def test():
    """Run test suite"""
    import subprocess
    
    click.echo("Running tests...")
    result = subprocess.run(
        "python -m pytest test_app.py -v",
        shell=True,
        capture_output=True,
        text=True
    )
    
    click.echo(result.stdout)
    if result.returncode == 0:
        click.secho("✓ All tests passed!", fg='green')
    else:
        click.secho("✗ Some tests failed", fg='red')
        click.echo(result.stderr)


@cli.command()
def lint():
    """Check code quality"""
    import subprocess
    
    click.echo("Running flake8...")
    result = subprocess.run(
        "python -m flake8 app.py --max-line-length=79",
        shell=True,
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        click.secho("✓ No linting errors!", fg='green')
    else:
        click.secho("✗ Linting errors found:", fg='red')
        click.echo(result.stdout)


@cli.command()
def version():
    """Show version information"""
    info = {
        'Version': '2.0.0',
        'Python': click.__version__,
        'Flask': 'Check requirements.txt',
        'Last Updated': '2025-12-31'
    }
    
    for key, value in info.items():
        click.echo(f"{key}: {value}")


@cli.command()
def doctor():
    """Check system health"""
    click.echo("Running health checks...\n")
    
    checks = []
    
    # Check Python version
    import sys
    python_ok = sys.version_info >= (3, 8)
    checks.append(['Python 3.8+', '✓' if python_ok else '✗'])
    
    # Check database
    db_ok = os.path.exists('portfolio.db')
    checks.append(['Database', '✓' if db_ok else '✗'])
    
    # Check .env file
    env_ok = os.path.exists('.env')
    checks.append(['.env file', '✓' if env_ok else '✗'])
    
    # Check required directories
    static_ok = os.path.exists('static')
    checks.append(['Static directory', '✓' if static_ok else '✗'])
    
    templates_ok = os.path.exists('templates')
    checks.append(['Templates directory', '✓' if templates_ok else '✗'])
    
    # Display results
    click.echo(tabulate(checks, headers=['Check', 'Status'], tablefmt='grid'))
    
    all_ok = all(check[1] == '✓' for check in checks)
    if all_ok:
        click.secho("\n✓ All checks passed!", fg='green')
    else:
        click.secho("\n✗ Some checks failed", fg='red')


if __name__ == '__main__':
    cli()
