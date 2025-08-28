# Fix the setup and configuration files with proper string formatting

# Setup script (fixed)
setup_code = '''#!/usr/bin/env python3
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
    
    print("\\n✅ Setup completed!")
    print("\\n🎯 Next steps:")
    print("1. Edit .env file with your API keys (optional for demo)")
    print("2. Run: python main.py")
    print("\\n💡 The system includes mock data for testing without API keys")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
'''

with open('setup.py', 'w') as f:
    f.write(setup_code)

print("✅ Setup script created (fixed)")

# Create simple demo runner
demo_runner = '''#!/usr/bin/env python3
"""
Demo runner that tests all components without requiring API keys
"""
import json
import sys
from datetime import datetime

def run_demo():
    """Run a quick demo of all system components"""
    print("🚀 CrewAI Twitter Sentiment Analysis Demo")
    print("="*50)
    
    try:
        # Test imports
        print("📦 Testing imports...")
        from models import TwitterUser, Tweet, SentimentResult
        from tools import MockTwitterDataCollectorTool, SentimentAnalyzerTool
        print("✅ All imports successful")
        
        # Test data collection
        print("\\n📊 Testing data collection...")
        collector = MockTwitterDataCollectorTool()
        raw_data = collector._run(user_count=3, tweets_per_user=10)
        data_obj = json.loads(raw_data)
        print(f"✅ Generated {len(data_obj['users'])} users and {len(data_obj['tweets'])} tweets")
        
        # Test sentiment analysis
        print("\\n🧠 Testing sentiment analysis...")
        analyzer = SentimentAnalyzerTool()
        sentiment_data = analyzer._run(raw_data)
        sentiment_obj = json.loads(sentiment_data)
        print(f"✅ Analyzed sentiment for {len(sentiment_obj)} tweets")
        
        # Show sample results
        print("\\n📋 Sample Results:")
        if sentiment_obj and len(sentiment_obj) > 0:
            sample = sentiment_obj[0]
            print(f"  Tweet: {sample.get('text', 'N/A')[:60]}...")
            print(f"  Sentiment: {sample.get('compound_score', 0):.3f}")
            print(f"  Tickers: {sample.get('tickers', [])}")
            print(f"  Direction: {sample.get('direction', 'neutral')}")
        
        print("\\n✅ Demo completed successfully!")
        print("\\n🎯 Ready to run full system with: python main.py")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Try running: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = run_demo()
    if not success:
        sys.exit(1)
'''

with open('demo.py', 'w') as f:
    f.write(demo_runner)

print("✅ Demo runner created")

print("\\n🎉 COMPLETE CREWAI SYSTEM READY!")
print("="*40)
print("\\n🚀 To get started immediately:")
print("  1. python setup.py     # Install dependencies") 
print("  2. python demo.py      # Quick test (optional)")
print("  3. python main.py      # Run full analysis")
print("\\n💡 Everything works with mock data - no API keys needed for testing!")
print("\\n📁 All files created successfully:")