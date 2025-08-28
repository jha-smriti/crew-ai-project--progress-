# CrewAI Twitter Sentiment Analysis System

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

### Quick Demo Test
```bash
python demo.py
```

### Full System Test
```bash
python main.py
```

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
├── demo.py                # Demo runner
├── requirements.txt       # Python dependencies
├── .env.template         # Environment template
├── .env                  # Your API keys (created by setup)
├── run.bat               # Windows batch runner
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
