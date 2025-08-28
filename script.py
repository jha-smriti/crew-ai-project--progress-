# Create the main project structure and files
import os
import json
from datetime import datetime

# Create requirements.txt
requirements = """crewai[tools]==0.74.0
litellm==1.52.0
python-dotenv==1.0.0
pandas==2.1.4
pydantic==2.5.2
playwright==1.40.0
requests==2.31.0
beautifulsoup4==4.12.2
textblob==0.17.1
vaderSentiment==3.3.2
yfinance==0.2.28
reportlab==4.0.7
openai==1.51.0
anthropic==0.34.0
"""

with open('requirements.txt', 'w') as f:
    f.write(requirements)

print("✅ Requirements file created")

# Create .env template
env_template = """# LLM Configuration
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Data Collection APIs
BRIGHTDATA_API_KEY=your_brightdata_api_key_here
TWITTER_BEARER_TOKEN=your_twitter_bearer_token_here

# Optional: Other LLM providers
GOOGLE_API_KEY=your_google_api_key_here
AZURE_API_KEY=your_azure_api_key_here
"""

with open('.env.template', 'w') as f:
    f.write(env_template)

print("✅ Environment template created")