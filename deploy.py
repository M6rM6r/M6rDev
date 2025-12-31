#!/usr/bin/env python3
"""
Complete deployment workflow:
1. Git commit & push
2. Build static files
3. Deploy to Firebase
"""
import subprocess
import sys
from pathlib import Path

def run_command(cmd, description):
    """Run a shell command"""
    print(f"\n{'='*60}")
    print(f"⚡ {description}")
    print(f"{'='*60}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr)
    if result.returncode != 0:
        print(f"❌ Failed: {description}")
        return False
    print(f"✅ Success: {description}")
    return True

def main():
    """Main deployment workflow"""
    print("\n🚀 M6R DEPLOYMENT WORKFLOW")
    print("="*60)
    
    # Step 1: Git Status
    print("\n📊 Checking git status...")
    subprocess.run("git status", shell=True)
    
    # Step 2: Git Add & Commit
    commit_msg = input("\n📝 Enter commit message (or press Enter for default): ").strip()
    if not commit_msg:
        commit_msg = "Update website content"
    
    if not run_command("git add .", "Staging all changes"):
        return False
    
    if not run_command(f'git commit -m "{commit_msg}"', "Committing changes"):
        print("⚠️  No changes to commit or commit failed")
    
    # Step 3: Git Push (if remote exists)
    result = subprocess.run("git remote -v", shell=True, capture_output=True, text=True)
    if result.stdout.strip():
        push = input("\n🔼 Push to GitHub? (y/n): ").lower()
        if push == 'y':
            if not run_command("git push", "Pushing to GitHub"):
                print("⚠️  Push failed - continuing with local deployment")
    else:
        print("\n⚠️  No remote repository configured")
        print("   To add one: git remote add origin <your-repo-url>")
    
    # Step 4: Build static files
    if not run_command("python build_web.py", "Building static website"):
        return False
    
    # Step 5: Deploy to Firebase
    deploy = input("\n🚀 Deploy to Firebase? (y/n): ").lower()
    if deploy == 'y':
        if not run_command("firebase deploy --only hosting", "Deploying to Firebase"):
            return False
        
        print("\n" + "="*60)
        print("✅ DEPLOYMENT COMPLETE!")
        print("="*60)
        print("\n🌐 Your site is live at:")
        print("   • https://m6r.site/")
        print("   • https://m6r-site.web.app/")
        print("\n💡 Clear browser cache (Ctrl+Shift+R) to see changes")
    
    return True

if __name__ == '__main__':
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Deployment cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
