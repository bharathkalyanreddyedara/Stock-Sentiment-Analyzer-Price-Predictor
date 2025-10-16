#!/usr/bin/env python3
"""
Setup script for Stock Sentiment Analyzer
This script helps install dependencies and run the application
"""

import subprocess
import sys
import os

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    else:
        print(f"✅ Python version {sys.version.split()[0]} is compatible")
        return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    try:
        # Install from requirements.txt
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def run_tests():
    """Run the test suite"""
    print("\n🧪 Running tests...")
    
    try:
        subprocess.check_call([sys.executable, "test_app.py"])
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Tests failed: {e}")
        return False

def run_app():
    """Run the Streamlit application"""
    print("\n🚀 Starting the application...")
    print("   The app will open in your browser at http://localhost:8501")
    print("   Press Ctrl+C to stop the application")
    
    try:
        subprocess.check_call([sys.executable, "-m", "streamlit", "run", "app.py"])
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start application: {e}")
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")

def main():
    """Main setup function"""
    print("🎯 Stock Sentiment Analyzer Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n💡 Try installing manually:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    
    # Run tests
    if not run_tests():
        print("\n⚠️ Tests failed, but you can still try running the app")
    
    # Ask user if they want to run the app
    print("\n" + "=" * 40)
    response = input("🚀 Do you want to start the application now? (y/n): ").lower().strip()
    
    if response in ['y', 'yes']:
        run_app()
    else:
        print("\n📝 To run the application later:")
        print("   streamlit run app.py")
        print("\n📖 For more information, see README.md")

if __name__ == "__main__":
    main() 