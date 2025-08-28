#!/usr/bin/env python3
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
        print("\n📊 Testing data collection...")
        collector = MockTwitterDataCollectorTool()
        raw_data = collector._run(user_count=3, tweets_per_user=10)
        data_obj = json.loads(raw_data)
        print(f"✅ Generated {len(data_obj['users'])} users and {len(data_obj['tweets'])} tweets")

        # Test sentiment analysis
        print("\n🧠 Testing sentiment analysis...")
        analyzer = SentimentAnalyzerTool()
        sentiment_data = analyzer._run(raw_data)
        sentiment_obj = json.loads(sentiment_data)
        print(f"✅ Analyzed sentiment for {len(sentiment_obj)} tweets")

        # Show sample results
        print("\n📋 Sample Results:")
        if sentiment_obj and len(sentiment_obj) > 0:
            sample = sentiment_obj[0]
            print(f"  Tweet: {sample.get('text', 'N/A')[:60]}...")
            print(f"  Sentiment: {sample.get('compound_score', 0):.3f}")
            print(f"  Tickers: {sample.get('tickers', [])}")
            print(f"  Direction: {sample.get('direction', 'neutral')}")

        print("\n✅ Demo completed successfully!")
        print("\n🎯 Ready to run full system with: python main.py")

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
