#!/usr/bin/env python3
"""
Setup script for Gesture Based Computer Interface
Installs dependencies, creates required directories, and optionally starts the application.
"""

import sys
import subprocess
import os
import argparse
from pathlib import Path


def check_python_version():
    """Check if Python version is 3.6 or higher"""
    if sys.version_info < (3, 6):
        print("Error: Python 3.6 or higher is required")
        sys.exit(1)
    print(f"✓ Python {sys.version.split()[0]} detected")


def install_dependencies():
    """Install required Python packages from requirements.txt"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False
    except FileNotFoundError:
        print("❌ requirements.txt file not found")
        return False


def create_directories():
    """Create required directories if they don't exist"""
    print("\n📁 Creating required directories...")
    directories = ["screenshots", "logs"]
    
    for directory in directories:
        dir_path = Path(directory)
        if not dir_path.exists():
            try:
                dir_path.mkdir(parents=True, exist_ok=True)
                print(f"✓ Created '{directory}' directory")
            except OSError as e:
                print(f"❌ Error creating '{directory}' directory: {e}")
                return False
        else:
            print(f"✓ Directory '{directory}' already exists")
    
    return True


def start_application():
    """Start the Virtual Mouse application"""
    print("\n🚀 Starting the application...")
    try:
        if os.path.exists("VirtualMouse.py"):
            subprocess.run([sys.executable, "VirtualMouse.py"])
        else:
            print("❌ VirtualMouse.py not found. Please check if the file exists.")
            return False
    except KeyboardInterrupt:
        print("\n⏹️  Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        return False
    return True


def main():
    """Main setup function"""
    parser = argparse.ArgumentParser(
        description="Setup script for Gesture Based Computer Interface"
    )
    parser.add_argument(
        "--run", "-r", 
        action="store_true", 
        help="Start the application after setup"
    )
    parser.add_argument(
        "--skip-deps", 
        action="store_true", 
        help="Skip dependency installation"
    )
    
    args = parser.parse_args()
    
    print("🖐️  Gesture Based Computer Interface - Setup Script")
    print("=" * 50)
    
    # Check Python version
    check_python_version()
    
    # Install dependencies (unless skipped)
    if not args.skip_deps:
        if not install_dependencies():
            print("\n❌ Setup failed during dependency installation")
            sys.exit(1)
    else:
        print("\n⏭️  Skipping dependency installation")
    
    # Create required directories
    if not create_directories():
        print("\n❌ Setup failed during directory creation")
        sys.exit(1)
    
    print("\n✅ Setup completed successfully!")
    
    # Start application if requested
    if args.run:
        start_application()
    else:
        print("\n💡 To start the application, run:")
        print("   python VirtualMouse.py")
        print("\n💡 Or run setup again with --run flag:")
        print("   python setup.py --run")


if __name__ == "__main__":
    main()