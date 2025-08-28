# Create setup and configuration files

# Setup script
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
    demo_env_content = '''# Demo Configuration - Replace with real API keys for production
OPENAI_API_KEY=demo-key-replace-with-real-openai-api-key
ANTHROPIC_API_KEY=demo-key-replace-with-real-anthropic-api-key

# Data Collection APIs (Optional for demo mode)
BRIGHTDATA_API_KEY=demo-key-replace-with-real-brightdata-key
TWITTER_BEARER_TOKEN=demo-key-replace-with-real-twitter-token

# System runs in demo mode with mock data if no real API keys provided
'''
    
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

# Make setup.py executable
os.chmod('setup.py', 0o755)

print("✅ Setup script created")

# Create config file
config_code = '''"""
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
'''

with open('config.py', 'w') as f:
    f.write(config_code)

print("✅ Configuration file created")

# Create comprehensive README
readme_code = '''# CrewAI Twitter Sentiment Analysis System

A production-ready multi-agent system built with CrewAI for analyzing sentiment of X (Twitter) creators with financial intelligence capabilities.

## 🚀 Features

- **Multi-Agent Architecture**: 4 specialized CrewAI agents working in coordination
- **CrewAI Flows**: Event-driven workflow orchestration with guardrails
- **LiteLLM Integration**: Support for multiple LLM providers (OpenAI, Anthropic, etc.)
- **Financial Intelligence**: Extracts ticker symbols and determines market sentiment direction
- **Comprehensive Reporting**: Generates detailed analysis reports with insights
- **Mock Data Support**: Runs with sample data for testing without API keys
- **Production Ready**: Includes error handling, logging, and validation

## 📋 System Architecture

### Agent Workflow
1. **Agent 1: X Data Collector** - Scrapes Twitter/X user data and tweets
2. **Agent 2: Sentiment Analyzer** - Performs NLP sentiment analysis and ticker extraction  
3. **Agent 3: Output Structure Organizer** - Organizes data with validation and aggregation
4. **Agent 4: Report Generator** - Creates comprehensive PDF/text reports

### Key Components
- **CrewAI Flow**: Orchestrates multi-agent workflow with state management
- **Guardrails**: Multi-level validation ensuring data quality and system reliability
- **Custom Tools**: Specialized tools for data collection, sentiment analysis, and reporting
- **Error Handling**: Comprehensive error handling and recovery mechanisms

## 🛠 Installation

### Option 1: Quick Setup (Recommended)
```bash
# Clone or download the project files
python setup.py
```

### Option 2: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.template .env

# Edit .env with your API keys (optional for demo)
nano .env
```

## 🔑 Configuration

### Environment Variables (.env)
```env
# Primary LLM (choose one)
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Optional: Data collection APIs
BRIGHTDATA_API_KEY=your_brightdata_api_key_here
TWITTER_BEARER_TOKEN=your_twitter_bearer_token_here
```

### System Configuration
Edit `config.py` to customize:
- Analysis parameters (user count, tweets per user)
- LLM settings (model selection, temperature)
- Sentiment analysis parameters
- Report formatting options
- Logging configuration

## 🏃‍♂️ Running the System

### Basic Usage
```bash
python main.py
```

### Demo Mode (No API Keys Required)
The system automatically runs in demo mode with mock data if no API keys are provided. This allows you to:
- Test the complete workflow
- See sample outputs
- Understand the system architecture
- Validate installation

### Production Mode
1. Add your OpenAI or Anthropic API key to `.env`
2. (Optional) Add Twitter API credentials for real data collection
3. Configure `ANALYSIS_CONFIG` in `config.py` for your requirements
4. Run: `python main.py`

## 📊 Output

The system generates:

### 1. Console Output
Real-time progress updates and logging information

### 2. Log File
Detailed execution logs saved to `twitter_sentiment_analysis.log`

### 3. Analysis Report
Comprehensive report file with:
- Executive summary
- User-level sentiment analysis
- Financial ticker analysis
- Market sentiment indicators
- Methodology and recommendations

### Sample Output Structure
```
📊 Process Summary:
  • Data Collection: ✅
  • Sentiment Analysis: ✅ 
  • Data Organization: ✅
  • Report Generation: ✅

📄 Report Location: twitter_sentiment_report_20250824_224530.txt
```

## 🔒 Guardrails and Validation

The system includes multiple validation layers:

### Input Validation
- Data format verification
- Required field validation
- Data completeness checks

### Process Validation  
- Sentiment score range validation (0-1 for individual scores, -1 to 1 for compound)
- Financial ticker format validation
- User and tweet count minimums

### Output Validation
- Report structure validation
- Data integrity checks
- Error state handling

## 🧪 Testing

### Unit Testing
```bash
python -m pytest tests/
```

### Manual Testing
1. Run with demo data: `python main.py`
2. Verify all phases complete successfully
3. Check generated report content
4. Review log files for any errors

## 🏗 Architecture Details

### CrewAI Flow Implementation
- **State Management**: Uses Pydantic models for type-safe state tracking
- **Event-Driven**: Each agent waits for upstream completion before starting
- **Error Recovery**: Graceful handling of agent failures with detailed error reporting

### Custom Tools
- **MockTwitterDataCollectorTool**: Generates realistic demo data for testing
- **SentimentAnalyzerTool**: VADER sentiment analysis with financial context
- **DataOrganizerTool**: Structures data with aggregations and summaries  
- **PDFReportGeneratorTool**: Creates comprehensive analysis reports

### Financial Intelligence
- **Ticker Extraction**: Pattern matching for $SYMBOL, #SYMBOL, and contextual mentions
- **Sentiment Direction**: Classifies ticker mentions as bullish/bearish/neutral
- **Confidence Scoring**: Provides reliability metrics for predictions

## 📈 Scaling for Production

### Performance Optimization
- Increase user count and tweets per user in `config.py`
- Add real Twitter API integration replacing mock data
- Implement caching for repeated API calls
- Add database storage for historical analysis

### Enhanced Features
- **Multi-modal Analysis**: Add image/video content analysis
- **Real-time Monitoring**: Stream processing for live sentiment tracking
- **Advanced Visualizations**: Interactive charts and dashboards
- **API Integration**: RESTful API for external system integration

## 🐛 Troubleshooting

### Common Issues

#### "No API key found" Error
- Add OPENAI_API_KEY or ANTHROPIC_API_KEY to `.env` file
- System runs in demo mode without API keys

#### Import Errors
- Run `pip install -r requirements.txt`
- Ensure all dependencies are installed

#### Flow Execution Failures
- Check log files for detailed error messages
- Verify internet connectivity for LLM API calls
- Ensure sufficient disk space for report generation

#### Validation Errors
- Review guardrail validation logic in `main.py`
- Check data formats match expected schemas in `models.py`

### Debug Mode
Enable verbose logging by setting in `config.py`:
```python
LOGGING_CONFIG = {
    "level": "DEBUG",
    # ... other settings
}
```

## 📄 File Structure

```
twitter-sentiment-analysis/
├── main.py                 # Main CrewAI Flow implementation
├── models.py              # Pydantic data models
├── tools.py               # Custom CrewAI tools
├── config.py              # System configuration
├── setup.py               # Quick setup script
├── requirements.txt       # Python dependencies
├── .env.template         # Environment template
├── .env                  # Your API keys (created by setup)
└── README.md             # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📜 License

This project is provided as-is for educational and demonstration purposes.

## 🔗 Resources

- [CrewAI Documentation](https://docs.crewai.com)
- [CrewAI Flows Guide](https://docs.crewai.com/concepts/flows)
- [LiteLLM Documentation](https://docs.litellm.ai)
- [VADER Sentiment Analysis](https://github.com/cjhutto/vaderSentiment)

---

**⚡ Quick Start**: Run `python setup.py` then `python main.py` to see the system in action!
'''

with open('README.md', 'w') as f:
    f.write(readme_code)

print("✅ README.md created")

# Create a quick run script for convenience
run_script = '''#!/usr/bin/env python3
"""
Quick run script for CrewAI Twitter Sentiment Analysis System
"""
import sys
import subprocess
from pathlib import Path

def main():
    print("🚀 CrewAI Twitter Sentiment Analysis System")
    print("="*50)
    
    # Check if main.py exists
    if not Path("main.py").exists():
        print("❌ main.py not found. Please ensure you're in the correct directory.")
        sys.exit(1)
    
    # Check if .env exists, if not run setup
    if not Path(".env").exists():
        print("🔧 Environment not configured. Running setup...")
        try:
            subprocess.check_call([sys.executable, "setup.py"])
        except subprocess.CalledProcessError:
            print("❌ Setup failed. Please run setup.py manually.")
            sys.exit(1)
    
    # Run the main system
    print("\\n🎯 Starting sentiment analysis...")
    try:
        subprocess.check_call([sys.executable, "main.py"])
    except subprocess.CalledProcessError as e:
        print(f"❌ Analysis failed with error: {e}")
        sys.exit(1)
    
    print("\\n✅ Analysis completed successfully!")

if __name__ == "__main__":
    main()
'''

with open('run.py', 'w') as f:
    f.write(run_script)

os.chmod('run.py', 0o755)

print("✅ Quick run script created")

print("\n🎉 COMPLETE CREWAI TWITTER SENTIMENT ANALYSIS SYSTEM CREATED!")
print("="*60)
print("\n📁 Generated Files:")
print("  • requirements.txt    - Python dependencies")
print("  • .env.template      - Environment template") 
print("  • models.py          - Pydantic data models")
print("  • tools.py           - Custom CrewAI tools")
print("  • main.py            - Main CrewAI Flow system")
print("  • config.py          - System configuration")
print("  • setup.py           - Quick setup script")
print("  • run.py             - Quick run script")
print("  • README.md          - Complete documentation")
print("\n🚀 READY TO RUN:")
print("  1. python setup.py   (install dependencies & setup)")
print("  2. python main.py     (run the analysis)")
print("  OR: python run.py     (one-command setup + run)")
print("\n💡 The system includes mock data and runs without API keys for testing!")