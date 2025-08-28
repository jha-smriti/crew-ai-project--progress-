"""
Configuration settings for CrewAI Twitter Sentiment Analysis System
"""
from typing import Dict, Any

# Analysis Configuration
ANALYSIS_CONFIG = {
    "user_count": 10,           # Number of Twitter users to analyze (demo: 10, production: 200+)
    "tweets_per_user": 20,      # Number of tweets per user (demo: 20, production: 50+)
    "analysis_days": 30,        # Look back period in days
    "min_followers": 1000,      # Minimum follower count for user selection
    "enable_mock_data": True,   # Use mock data when API keys not available
}

# LLM Configuration
LLM_CONFIG = {
    "primary_model": "gpt-4o-mini",
    "fallback_model": "claude-3-haiku-20240307",
    "temperature": 0.1,
    "max_tokens": 4000,
    "timeout": 120,
}

# Sentiment Analysis Configuration  
SENTIMENT_CONFIG = {
    "confidence_threshold": 0.6,    # Minimum confidence for sentiment classification
    "ticker_min_length": 1,         # Minimum ticker symbol length
    "ticker_max_length": 5,         # Maximum ticker symbol length
    "bullish_words": [
        "buy", "bull", "bullish", "long", "calls", "moon", "rocket", "pump", 
        "up", "rise", "breakout", "rally", "surge"
    ],
    "bearish_words": [
        "sell", "bear", "bearish", "short", "puts", "crash", "dump", "down", 
        "fall", "collapse", "decline", "drop"
    ]
}

# Report Configuration
REPORT_CONFIG = {
    "include_charts": True,
    "max_users_in_summary": 10,
    "max_tickers_in_summary": 20,
    "output_format": "text",        # "text" or "pdf" (pdf requires reportlab)
    "include_methodology": True,
}

# Logging Configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": "twitter_sentiment_analysis.log",
    "max_file_size": 10 * 1024 * 1024,  # 10MB
    "backup_count": 5,
}

# Guardrails Configuration
GUARDRAILS_CONFIG = {
    "min_users": 1,                 # Minimum users for valid analysis
    "min_tweets": 10,               # Minimum tweets for valid analysis
    "max_retries": 3,               # Maximum retries for failed operations
    "timeout_seconds": 300,         # Timeout for each phase
    "validate_sentiment_scores": True,
    "validate_ticker_format": True,
}

def get_config() -> Dict[str, Any]:
    """Get complete configuration dictionary"""
    return {
        "analysis": ANALYSIS_CONFIG,
        "llm": LLM_CONFIG,
        "sentiment": SENTIMENT_CONFIG,
        "report": REPORT_CONFIG,
        "logging": LOGGING_CONFIG,
        "guardrails": GUARDRAILS_CONFIG,
    }
