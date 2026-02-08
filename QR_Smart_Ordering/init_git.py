#!/usr/bin/env python3
"""
Initialize Git repository without using terminal
"""
import os
import subprocess
import sys

def init_git():
    project_path = r"c:\Users\bejja\Mini project 1\QR_Smart_Ordering"
    
    if not os.path.exists(project_path):
        print(f"❌ Project path not found: {project_path}")
        return False
    
    os.chdir(project_path)
    
    try:
        # Configure Git
        print("🔧 Configuring Git...")
        subprocess.run(["git", "config", "--global", "user.name", "Harshini"], check=True)
        subprocess.run(["git", "config", "--global", "user.email", "harshini@example.com"], check=True)
        print("✅ Git configured")
        
        # Initialize repository
        print("📦 Initializing Git repository...")
        subprocess.run(["git", "init"], check=True)
        print("✅ Repository initialized")
        
        # Add all files
        print("📝 Adding files...")
        subprocess.run(["git", "add", "."], check=True)
        print("✅ Files added")
        
        # Create first commit
        print("💾 Creating first commit...")
        subprocess.run(["git", "commit", "-m", "Initial commit: QR Smart Ordering System with token generation"], check=True)
        print("✅ First commit created")
        
        print("\n✨ Git repository initialized successfully!")
        print("\n📌 Next steps:")
        print("1. Go to https://github.com/Harshini/QR-Smart-Ordering-System")
        print("2. Copy the repository URL")
        print("3. In VS Code, open Source Control")
        print("4. Click 'Publish to GitHub'")
        print("5. Paste the URL when prompted")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = init_git()
    sys.exit(0 if success else 1)
