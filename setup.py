#!/usr/bin/env python3
"""
Quick setup script for CrewAI Twitter Sentiment Analysis System
"""
import os
import sys
import subprocess
from pathlib import Path

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False
    return True

def setup_environment():
    """Setup environment file"""
    env_file = Path(".env")
    env_template = Path(".env.template")

    if not env_file.exists() and env_template.exists():
        print("🔧 Setting up environment file...")
        # Copy template to .env
        with open(env_template, 'r') as template:
            content = template.read()

        with open(env_file, 'w') as env:
            env.write(content)

        print("✅ Environment file created (.env)")
        print("⚠️  Please edit .env file and add your API keys")
        return True
    elif env_file.exists():
        print("✅ Environment file already exists")
        return True
    else:
        print("❌ No environment template found")
        return False

def create_demo_env():
    """Create a demo .env file with placeholder values"""
    demo_env_content = """# Demo Configuration - Replace with real API keys for production
OPENAI_API_KEY=demo-key-replace-with-real-openai-api-key
ANTHROPIC_API_KEY=demo-key-replace-with-real-anthropic-api-key

# Data Collection APIs (Optional for demo mode)
BRIGHTDATA_API_KEY=demo-key-replace-with-real-brightdata-key
TWITTER_BEARER_TOKEN=demo-key-replace-with-real-twitter-token

# System runs in demo mode with mock data if no real API keys provided
"""

    with open('.env', 'w') as f:
        f.write(demo_env_content)

    print("✅ Demo environment file created")
    print("💡 System will run with mock data. Add real API keys to .env for production use")

def main():
    print("🚀 CrewAI Twitter Sentiment Analysis Setup")
    print("="*50)

    # Install requirements
    if not install_requirements():
        print("❌ Setup failed - could not install requirements")
        return False

    # Setup environment
    if not setup_environment():
        print("🔧 Creating demo environment...")
        create_demo_env()

    print("\n✅ Setup completed!")
    print("\n🎯 Next steps:")
    print("1. Edit .env file with your API keys (optional for demo)")
    print("2. Run: python main.py")
    print("\n💡 The system includes mock data for testing without API keys")

    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
