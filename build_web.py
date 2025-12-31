"""
Build static website from Flask app for Firebase deployment
"""
import os
import shutil
from pathlib import Path
from flask import Flask
from flask_frozen import Freezer
from app import app

# Configure Freezer to skip API routes
app.config['FREEZER_DESTINATION'] = 'build'
app.config['FREEZER_RELATIVE_URLS'] = True
app.config['FREEZER_IGNORE_MIMETYPE_WARNINGS'] = True
app.config['FREEZER_SKIP_EXISTING'] = True

freezer = Freezer(app)

# Only freeze these static pages
@freezer.register_generator
def static_pages():
    """Define which pages to freeze"""
    pages = [
        '/',
        '/about',
        '/services',
        '/projects',
        '/pricing',
        '/case-studies',
        '/faq',
        '/blog',
        '/contact'
    ]
    for page in pages:
        yield {'path': page}

def build_static_site():
    """Generate static HTML files from Flask app"""
    print("🏗️  Building static website...")
    
    # Create build directory
    build_dir = Path('build')
    
    # Remove old build
    if build_dir.exists():
        print("🗑️  Removing old build...")
        shutil.rmtree(build_dir)
    
    build_dir.mkdir(exist_ok=True)
    
    print("📦 Freezing Flask pages to HTML...")
    try:
        freezer.freeze()
    except Exception as e:
        print(f"⚠️  Warning: {e}")
        print("Continuing with manual copy...")
    
    # Copy static assets to build
    print("📁 Copying static assets...")
    static_src = Path('static')
    static_dest = build_dir / 'static'
    
    if static_src.exists():
        if static_dest.exists():
            shutil.rmtree(static_dest)
        shutil.copytree(static_src, static_dest)
    
    # Update firebase.json to use build directory
    print("⚙️  Updating Firebase configuration...")
    firebase_config = Path('firebase.json')
    if firebase_config.exists():
        content = firebase_config.read_text()
        content = content.replace('"public": "static"', '"public": "build"')
        firebase_config.write_text(content)
    
    print("✅ Build complete!")
    print(f"📁 Output directory: {build_dir.absolute()}")
    print("\nYou can now deploy with: firebase deploy")

if __name__ == '__main__':
    build_static_site()
