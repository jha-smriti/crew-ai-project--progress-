# Create the main CrewAI Flow implementation
main_flow_code = '''import os
import json
import logging
from datetime import datetime
from typing import Dict, Any, Tuple
from dotenv import load_dotenv

# CrewAI imports
from crewai import Agent, Task, Crew, Process, LLM
from crewai.flow.flow import Flow, listen, start
from crewai_tools import FileReadTool, FileWriteTool

# Local imports
from models import FlowState, SentimentDirection
from tools import (
    MockTwitterDataCollectorTool,
    SentimentAnalyzerTool,
    DataOrganizerTool,
    PDFReportGeneratorTool
)

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('twitter_sentiment_analysis.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class TwitterSentimentFlow(Flow[FlowState]):
    """
    CrewAI Flow for Twitter Sentiment Analysis with Guardrails
    """
    
    def __init__(self):
        super().__init__()
        
        # Initialize LLM with fallback support
        self.llm = self._initialize_llm()
        
        # Initialize custom tools
        self.twitter_tool = MockTwitterDataCollectorTool()
        self.sentiment_tool = SentimentAnalyzerTool()
        self.organizer_tool = DataOrganizerTool()
        self.report_tool = PDFReportGeneratorTool()
        
        logger.info("TwitterSentimentFlow initialized successfully")
    
    def _initialize_llm(self) -> LLM:
        """Initialize LLM with fallback providers"""
        try:
            # Try OpenAI first
            if os.getenv("OPENAI_API_KEY"):
                return LLM(
                    model="gpt-4o-mini",
                    api_key=os.getenv("OPENAI_API_KEY")
                )
            # Fallback to Anthropic
            elif os.getenv("ANTHROPIC_API_KEY"):
                return LLM(
                    model="claude-3-haiku-20240307",
                    api_key=os.getenv("ANTHROPIC_API_KEY")
                )
            else:
                logger.warning("No API keys found, using default configuration")
                return LLM(model="gpt-3.5-turbo")
        except Exception as e:
            logger.error(f"Error initializing LLM: {str(e)}")
            return LLM(model="gpt-3.5-turbo")
    
    @start()
    def initialize_analysis(self) -> FlowState:
        """Initialize the sentiment analysis flow"""
        logger.info("🚀 Starting Twitter Sentiment Analysis Flow")
        
        # Initialize flow state
        state = FlowState()
        
        return state
    
    @listen(initialize_analysis)
    def collect_data(self, state: FlowState) -> FlowState:
        """Execute data collection phase"""
        logger.info("📊 Phase 1: Collecting Twitter data...")
        
        try:
            # Create data collection agent
            data_collector = Agent(
                role="X (Twitter) Data Collection Specialist",
                goal="Collect comprehensive Twitter data for sentiment analysis",
                backstory="""You are an expert in social media data collection with deep knowledge of 
                Twitter/X platform. You excel at gathering large-scale social media data efficiently 
                while ensuring data quality and completeness.""",
                tools=[self.twitter_tool],
                llm=self.llm,
                verbose=True,
                allow_delegation=False
            )
            
            # Create data collection task
            collect_task = Task(
                description="""Collect Twitter data for sentiment analysis:
                1. Gather data from diverse Twitter users who frequently discuss financial topics
                2. Focus on users with substantial follower counts and regular posting activity  
                3. Collect recent tweets (last 30 days) with good engagement
                4. Ensure data includes user profiles, tweet text, timestamps, and engagement metrics
                5. Target users who mention financial tickers, stocks, crypto, or trading topics
                
                Parameters:
                - User count: 10 (for demo purposes)
                - Tweets per user: 20
                """,
                expected_output="JSON formatted dataset with user profiles and tweets, including metadata like usernames, follower counts, tweet text, timestamps, and engagement metrics",
                agent=data_collector
            )
            
            # Execute collection crew
            collection_crew = Crew(
                agents=[data_collector],
                tasks=[collect_task],
                process=Process.sequential,
                verbose=True
            )
            
            # Run the collection
            result = collection_crew.kickoff(inputs={"user_count": 10, "tweets_per_user": 20})
            
            # Validate and store result
            is_valid, validated_data = self._validate_data_collection(result.raw)
            if is_valid:
                state.collected_data = validated_data
                logger.info("✅ Data collection completed successfully")
            else:
                error_msg = f"Data collection validation failed: {validated_data}"
                logger.error(error_msg)
                state.errors.append(error_msg)
                
        except Exception as e:
            error_msg = f"Error in data collection: {str(e)}"
            logger.error(error_msg)
            state.errors.append(error_msg)
        
        return state
    
    @listen(collect_data)
    def analyze_sentiment(self, state: FlowState) -> FlowState:
        """Execute sentiment analysis phase"""
        logger.info("🧠 Phase 2: Analyzing sentiment and extracting tickers...")
        
        if not state.collected_data or state.errors:
            logger.error("Cannot proceed with sentiment analysis - no valid collected data")
            state.errors.append("No valid data for sentiment analysis")
            return state
        
        try:
            # Create sentiment analysis agent
            sentiment_analyzer = Agent(
                role="Social Media Sentiment Analysis Expert",
                goal="Analyze sentiment of tweets and extract financial ticker symbols with directional indicators",
                backstory="""You are a specialist in Natural Language Processing and sentiment analysis, 
                particularly focused on financial social media content. You can accurately identify 
                sentiment patterns and extract meaningful financial indicators from social media posts.""",
                tools=[self.sentiment_tool],
                llm=self.llm,
                verbose=True,
                allow_delegation=False
            )
            
            # Create sentiment analysis task
            sentiment_task = Task(
                description="""Perform comprehensive sentiment analysis on collected tweets:
                1. Analyze sentiment using VADER sentiment analysis optimized for social media
                2. Extract financial ticker symbols (e.g., $AAPL, $TSLA, $BTC) from tweet text
                3. Determine directional sentiment (bullish/bearish/neutral) for each ticker mention
                4. Calculate confidence scores for sentiment predictions
                5. Identify overall sentiment trends across all tweets
                6. Handle financial jargon, emojis, and social media specific language patterns
                """,
                expected_output="Structured sentiment analysis results including positive/negative/neutral scores, financial tickers with directional indicators, confidence scores, and overall sentiment classifications",
                agent=sentiment_analyzer
            )
            
            # Execute sentiment crew
            sentiment_crew = Crew(
                agents=[sentiment_analyzer],
                tasks=[sentiment_task],
                process=Process.sequential,
                verbose=True
            )
            
            # Run sentiment analysis
            result = sentiment_crew.kickoff(inputs={"tweets_json": state.collected_data})
            
            # Validate and store result
            is_valid, validated_data = self._validate_sentiment_output(result.raw)
            if is_valid:
                state.sentiment_data = validated_data
                logger.info("✅ Sentiment analysis completed successfully")
            else:
                error_msg = f"Sentiment analysis validation failed: {validated_data}"
                logger.error(error_msg)
                state.errors.append(error_msg)
                
        except Exception as e:
            error_msg = f"Error in sentiment analysis: {str(e)}"
            logger.error(error_msg)
            state.errors.append(error_msg)
        
        return state
    
    @listen(analyze_sentiment)
    def organize_output(self, state: FlowState) -> FlowState:
        """Execute data organization phase"""
        logger.info("📋 Phase 3: Organizing output data...")
        
        if not state.collected_data or not state.sentiment_data or state.errors:
            logger.error("Cannot proceed with data organization - missing required data")
            state.errors.append("Missing data for organization phase")
            return state
        
        try:
            # Create output organizer agent
            organizer = Agent(
                role="Data Structure and Organization Specialist",
                goal="Organize analyzed data into consistent, well-structured format ready for reporting",
                backstory="""You are meticulous in data organization with expertise in creating clean, 
                structured datasets. You ensure data integrity, handle missing values, and create 
                consistent formatting across all outputs for downstream processing.""",
                tools=[self.organizer_tool, FileWriteTool()],
                llm=self.llm,
                verbose=True,
                allow_delegation=False
            )
            
            # Create organization task
            organize_task = Task(
                description="""Structure and organize all analysis results into clean, consistent format:
                1. Combine user data with corresponding sentiment analysis results
                2. Create user-level aggregations and summaries
                3. Calculate summary statistics across all users and tweets
                4. Identify top mentioned financial tickers and their sentiment distributions
                5. Validate data integrity and handle any missing or malformed data
                6. Create hierarchical data structure suitable for report generation
                7. Generate overall market sentiment indicators
                """,
                expected_output="Well-organized dataset with consistent schema, user-level summaries, aggregate statistics, top ticker analysis, and clean data ready for comprehensive report generation",
                agent=organizer
            )
            
            # Execute organization crew
            organization_crew = Crew(
                agents=[organizer],
                tasks=[organize_task],
                process=Process.sequential,
                verbose=True
            )
            
            # Run organization
            result = organization_crew.kickoff(inputs={
                "raw_data": state.collected_data,
                "sentiment_data": state.sentiment_data
            })
            
            # Validate and store result
            is_valid, validated_data = self._validate_organization_output(result.raw)
            if is_valid:
                state.organized_data = validated_data
                logger.info("✅ Data organization completed successfully")
            else:
                error_msg = f"Data organization validation failed: {validated_data}"
                logger.error(error_msg)
                state.errors.append(error_msg)
                
        except Exception as e:
            error_msg = f"Error in data organization: {str(e)}"
            logger.error(error_msg)
            state.errors.append(error_msg)
        
        return state
    
    @listen(organize_output)
    def generate_report(self, state: FlowState) -> FlowState:
        """Execute report generation phase"""
        logger.info("📄 Phase 4: Generating final report...")
        
        if not state.organized_data or state.errors:
            logger.error("Cannot proceed with report generation - missing organized data")
            state.errors.append("Missing organized data for report generation")
            return state
        
        try:
            # Create report generator agent
            report_generator = Agent(
                role="Financial Social Media Report Writer",
                goal="Generate comprehensive reports summarizing sentiment analysis findings with actionable insights",
                backstory="""You are an experienced financial analyst and technical writer who excels 
                at creating clear, actionable reports from complex data analysis results. You understand 
                both technical analysis and business communication, creating reports suitable for 
                decision makers and analysts.""",
                tools=[self.report_tool],
                llm=self.llm,
                verbose=True,
                allow_delegation=False
            )
            
            # Create report generation task
            report_task = Task(
                description="""Create comprehensive report summarizing sentiment analysis findings:
                1. Generate executive summary with key insights and recommendations
                2. Include detailed methodology section explaining analysis approach
                3. Present user-level analysis with top influencers and their sentiment patterns
                4. Analyze financial ticker mentions and sentiment distributions
                5. Identify trending topics and sentiment shifts
                6. Provide market sentiment indicators and potential investment implications
                7. Include data visualizations and charts where appropriate
                8. Make recommendations based on sentiment analysis findings
                """,
                expected_output="Professional report (text format for demo) with executive summary, detailed findings, user analysis, ticker sentiment breakdown, methodology, and actionable recommendations based on social media sentiment analysis",
                agent=report_generator
            )
            
            # Execute report crew
            report_crew = Crew(
                agents=[report_generator],
                tasks=[report_task],
                process=Process.sequential,
                verbose=True
            )
            
            # Run report generation
            result = report_crew.kickoff(inputs={"organized_data": state.organized_data})
            
            # Store report result
            if result.raw and "error" not in result.raw.lower():
                state.report_path = result.raw
                logger.info("✅ Report generation completed successfully")
            else:
                error_msg = f"Report generation failed: {result.raw}"
                logger.error(error_msg)
                state.errors.append(error_msg)
                
        except Exception as e:
            error_msg = f"Error in report generation: {str(e)}"
            logger.error(error_msg)
            state.errors.append(error_msg)
        
        return state
    
    # Guardrail Functions
    def _validate_data_collection(self, result: str) -> Tuple[bool, str]:
        """Validate data collection output with guardrails"""
        try:
            data = json.loads(result)
            
            # Check for error in result
            if "error" in data:
                return False, f"Collection error: {data['error']}"
            
            # Validate required fields
            if "users" not in data or "tweets" not in data:
                return False, "Missing required fields: users or tweets"
            
            users = data.get("users", [])
            tweets = data.get("tweets", [])
            
            # Validate minimum data requirements
            if len(users) < 1:
                return False, "Insufficient user data collected (minimum 1 required)"
            
            if len(tweets) < 10:
                return False, "Insufficient tweet data collected (minimum 10 required)"
            
            # Validate user data structure
            for user in users:
                required_user_fields = ["username", "user_id"]
                if not all(field in user for field in required_user_fields):
                    return False, f"Invalid user data structure - missing required fields"
            
            # Validate tweet data structure
            for tweet in tweets:
                required_tweet_fields = ["tweet_id", "text", "author_username"]
                if not all(field in tweet for field in required_tweet_fields):
                    return False, f"Invalid tweet data structure - missing required fields"
            
            logger.info(f"Data validation passed: {len(users)} users, {len(tweets)} tweets")
            return True, result
            
        except json.JSONDecodeError:
            return False, "Invalid JSON format in data collection result"
        except Exception as e:
            return False, f"Data collection validation error: {str(e)}"
    
    def _validate_sentiment_output(self, result: str) -> Tuple[bool, str]:
        """Validate sentiment analysis output with guardrails"""
        try:
            data = json.loads(result)
            
            # Check for error in result
            if isinstance(data, dict) and "error" in data:
                return False, f"Sentiment analysis error: {data['error']}"
            
            # Validate it's a list of sentiment results
            if not isinstance(data, list):
                return False, "Sentiment data must be a list of results"
            
            if len(data) < 1:
                return False, "No sentiment analysis results found"
            
            # Validate sentiment result structure
            required_fields = ['text', 'positive_score', 'negative_score', 'neutral_score', 'compound_score']
            for item in data:
                if not all(field in item for field in required_fields):
                    return False, f"Missing required sentiment fields: {required_fields}"
                
                # Validate score ranges
                scores = [item.get('positive_score', 0), item.get('negative_score', 0), item.get('neutral_score', 0)]
                if not all(0 <= score <= 1 for score in scores):
                    return False, "Sentiment scores must be between 0 and 1"
                
                compound = item.get('compound_score', 0)
                if not -1 <= compound <= 1:
                    return False, "Compound score must be between -1 and 1"
            
            logger.info(f"Sentiment validation passed: {len(data)} sentiment results")
            return True, result
            
        except json.JSONDecodeError:
            return False, "Invalid JSON format in sentiment analysis result"
        except Exception as e:
            return False, f"Sentiment validation error: {str(e)}"
    
    def _validate_organization_output(self, result: str) -> Tuple[bool, str]:
        """Validate data organization output with guardrails"""
        try:
            data = json.loads(result)
            
            # Check for error in result
            if "error" in data:
                return False, f"Organization error: {data['error']}"
            
            # Validate required top-level fields
            required_fields = ["analysis_date", "total_users", "total_tweets", "users_analysis"]
            if not all(field in data for field in required_fields):
                return False, f"Missing required organization fields: {required_fields}"
            
            # Validate users_analysis structure
            users_analysis = data.get("users_analysis", [])
            if not isinstance(users_analysis, list):
                return False, "users_analysis must be a list"
            
            logger.info(f"Organization validation passed")
            return True, result
            
        except json.JSONDecodeError:
            return False, "Invalid JSON format in organization result"
        except Exception as e:
            return False, f"Organization validation error: {str(e)}"


def main():
    """Main execution function"""
    # Load environment variables
    load_dotenv()
    
    # Create and run the flow
    try:
        logger.info("Initializing TwitterSentimentFlow...")
        flow = TwitterSentimentFlow()
        
        logger.info("Starting flow execution...")
        final_state = flow.kickoff()
        
        # Print results
        if final_state.errors:
            logger.error("Flow completed with errors:")
            for error in final_state.errors:
                logger.error(f"  - {error}")
        else:
            logger.info("✅ Flow completed successfully!")
            
        if final_state.report_path:
            logger.info(f"📄 Report generated: {final_state.report_path}")
        
        # Print summary
        print("\\n" + "="*50)
        print("TWITTER SENTIMENT ANALYSIS FLOW COMPLETED")
        print("="*50)
        
        if final_state.errors:
            print("\\n❌ ERRORS ENCOUNTERED:")
            for error in final_state.errors:
                print(f"  • {error}")
        else:
            print("\\n✅ ALL PHASES COMPLETED SUCCESSFULLY")
        
        if final_state.report_path:
            print(f"\\n📄 Report Location: {final_state.report_path}")
        
        print("\\n📊 Process Summary:")
        print(f"  • Data Collection: {'✅' if final_state.collected_data else '❌'}")
        print(f"  • Sentiment Analysis: {'✅' if final_state.sentiment_data else '❌'}")
        print(f"  • Data Organization: {'✅' if final_state.organized_data else '❌'}")
        print(f"  • Report Generation: {'✅' if final_state.report_path else '❌'}")
        
        return final_state
        
    except Exception as e:
        logger.error(f"Flow execution failed: {str(e)}")
        raise


if __name__ == "__main__":
    result = main()
'''

with open('main.py', 'w') as f:
    f.write(main_flow_code)

print("✅ Main CrewAI Flow implementation created")