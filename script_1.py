# Create data models
models_code = '''from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any
from datetime import datetime
from enum import Enum

class SentimentDirection(str, Enum):
    BULLISH = "bullish"
    BEARISH = "bearish"
    NEUTRAL = "neutral"

class TwitterUser(BaseModel):
    username: str
    user_id: str
    follower_count: int = 0
    following_count: int = 0
    tweet_count: int = 0
    bio: Optional[str] = None
    location: Optional[str] = None
    verified: bool = False

class Tweet(BaseModel):
    tweet_id: str
    text: str
    created_at: datetime
    author_username: str
    retweet_count: int = 0
    like_count: int = 0
    reply_count: int = 0
    hashtags: List[str] = []
    mentions: List[str] = []

class SentimentResult(BaseModel):
    text: str
    positive_score: float = Field(ge=0, le=1)
    negative_score: float = Field(ge=0, le=1) 
    neutral_score: float = Field(ge=0, le=1)
    compound_score: float = Field(ge=-1, le=1)
    tickers: List[str] = []
    direction: Optional[SentimentDirection] = None
    confidence: float = Field(ge=0, le=1, default=0.5)

class UserSentimentAnalysis(BaseModel):
    user: TwitterUser
    tweets: List[Tweet]
    sentiment_results: List[SentimentResult]
    overall_sentiment: SentimentDirection
    avg_compound_score: float
    financial_tickers: Dict[str, SentimentDirection] = {}
    
class AnalysisReport(BaseModel):
    analysis_date: datetime
    total_users: int
    total_tweets: int
    users_analysis: List[UserSentimentAnalysis]
    summary_statistics: Dict[str, Any]
    top_tickers: Dict[str, int]
    overall_market_sentiment: SentimentDirection

class FlowState(BaseModel):
    """State management for CrewAI Flow"""
    collected_data: Optional[str] = None
    sentiment_data: Optional[str] = None
    organized_data: Optional[str] = None
    report_path: Optional[str] = None
    errors: List[str] = []
'''

with open('models.py', 'w') as f:
    f.write(models_code)

print("✅ Data models created")

# Create custom tools
tools_code = '''import json
import re
import requests
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from crewai.tools import BaseTool
from pydantic import BaseModel
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
from models import TwitterUser, Tweet, SentimentResult, SentimentDirection
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TwitterScrapingInput(BaseModel):
    user_count: int = 200
    tweets_per_user: int = 50

class MockTwitterDataCollectorTool(BaseTool):
    """
    Mock Twitter Data Collector Tool for demonstration purposes
    In production, replace with actual BrightData MCP or Twitter API integration
    """
    name: str = "Mock Twitter Data Collector"
    description: str = "Collects mock Twitter data for testing and demonstration"
    
    def _run(self, user_count: int = 10, tweets_per_user: int = 20) -> str:
        """Generate realistic mock Twitter data for testing"""
        try:
            logger.info(f"Collecting mock data for {user_count} users with {tweets_per_user} tweets each")
            
            # Sample financial usernames and content
            sample_users = [
                "CryptoTrader2025", "StockMaven", "WSBAlpha", "FinanceGuru", "MarketWiz",
                "TechAnalyst", "CoinWhisperer", "BullMarketBro", "TradingPro", "InvestorJoe",
                "DeFiExpert", "StockPicker", "FuturesTrader", "CryptoQueen", "MarketMaker"
            ]
            
            financial_terms = [
                "$AAPL", "$TSLA", "$GOOGL", "$MSFT", "$NVDA", "$BTC", "$ETH", "$DOGE",
                "bullish", "bearish", "moon", "crash", "pump", "dump", "HODL", "diamond hands"
            ]
            
            tweet_templates = [
                "Just bought more {ticker}! Looking {direction} 🚀",
                "Technical analysis shows {ticker} is ready to {direction}",
                "Market sentiment for {ticker} is extremely {direction}",
                "{ticker} breaking resistance! Time to {action}",
                "My {direction} thesis on {ticker} playing out perfectly",
                "Portfolio update: Added {ticker} position, feeling {direction}",
                "Chart analysis: {ticker} shows {direction} patterns emerging",
                "News catalyst for {ticker} - expect {direction} movement"
            ]
            
            users = []
            tweets = []
            
            for i in range(min(user_count, len(sample_users))):
                username = sample_users[i]
                user = TwitterUser(
                    username=username,
                    user_id=f"user_{i+1}",
                    follower_count=random.randint(1000, 100000),
                    following_count=random.randint(100, 5000),
                    tweet_count=random.randint(500, 10000),
                    bio=f"Financial content creator and trader | Not financial advice",
                    location="United States",
                    verified=random.choice([True, False])
                )
                users.append(user)
                
                # Generate tweets for this user
                for j in range(tweets_per_user):
                    ticker = random.choice(["$AAPL", "$TSLA", "$NVDA", "$BTC", "$ETH", "$GOOGL"])
                    direction = random.choice(["bullish", "bearish", "neutral"])
                    action = "buy" if direction == "bullish" else "sell" if direction == "bearish" else "hold"
                    
                    template = random.choice(tweet_templates)
                    text = template.format(ticker=ticker, direction=direction, action=action)
                    
                    # Add some random financial terms
                    if random.random() < 0.3:
                        text += f" #{random.choice(financial_terms).replace('$', '')}"
                    
                    tweet = Tweet(
                        tweet_id=f"tweet_{i}_{j}",
                        text=text,
                        created_at=datetime.now() - timedelta(days=random.randint(0, 30)),
                        author_username=username,
                        retweet_count=random.randint(0, 1000),
                        like_count=random.randint(0, 5000),
                        reply_count=random.randint(0, 100),
                        hashtags=[],
                        mentions=[]
                    )
                    tweets.append(tweet)
            
            result_data = {
                "users": [user.dict() for user in users],
                "tweets": [tweet.dict() for tweet in tweets]
            }
            
            logger.info(f"Generated {len(users)} users and {len(tweets)} tweets")
            return json.dumps(result_data, default=str)
            
        except Exception as e:
            logger.error(f"Error generating mock data: {str(e)}")
            return json.dumps({"error": str(e)})

class SentimentAnalyzerTool(BaseTool):
    name: str = "Financial Sentiment Analyzer"
    description: str = "Analyzes sentiment of tweets and extracts financial tickers with directional indicators"
    
    def __init__(self):
        super().__init__()
        self.vader_analyzer = SentimentIntensityAnalyzer()
        self.ticker_patterns = [
            r'\\$[A-Z]{1,5}\\b',  # $AAPL format
            r'\\b[A-Z]{1,5}\\b(?=\\s+(?:stock|shares|price|calls|puts))',  # AAPL stock
            r'#[A-Z]{1,5}\\b'  # #AAPL format
        ]
    
    def _run(self, tweets_json: str) -> str:
        """Analyze sentiment and extract financial tickers from tweets"""
        try:
            logger.info("Starting sentiment analysis...")
            tweets_data = json.loads(tweets_json)
            results = []
            
            for tweet_data in tweets_data.get('tweets', []):
                if isinstance(tweet_data, str):
                    # Handle case where tweet is just text
                    text = tweet_data
                else:
                    # Handle case where tweet is a dict
                    text = tweet_data.get('text', str(tweet_data))
                
                sentiment_result = self._analyze_tweet_sentiment(text)
                results.append(sentiment_result.dict())
            
            logger.info(f"Analyzed sentiment for {len(results)} tweets")
            return json.dumps(results)
            
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {str(e)}")
            return json.dumps({"error": str(e)})
    
    def _analyze_tweet_sentiment(self, text: str) -> SentimentResult:
        """Perform sentiment analysis on individual tweet"""
        try:
            # Clean text
            cleaned_text = self._clean_text(text)
            
            # VADER sentiment analysis
            vader_scores = self.vader_analyzer.polarity_scores(cleaned_text)
            
            # Extract financial tickers
            tickers = self._extract_tickers(text)
            
            # Determine financial direction if tickers found
            direction = self._determine_financial_direction(cleaned_text, tickers)
            
            # Calculate confidence based on compound score magnitude
            confidence = abs(vader_scores['compound'])
            
            return SentimentResult(
                text=text,
                positive_score=vader_scores['pos'],
                negative_score=vader_scores['neg'],
                neutral_score=vader_scores['neu'],
                compound_score=vader_scores['compound'],
                tickers=tickers,
                direction=direction,
                confidence=confidence
            )
        except Exception as e:
            logger.error(f"Error analyzing individual tweet: {str(e)}")
            return SentimentResult(
                text=text,
                positive_score=0.0,
                negative_score=0.0,
                neutral_score=1.0,
                compound_score=0.0,
                tickers=[],
                direction=SentimentDirection.NEUTRAL,
                confidence=0.0
            )
    
    def _clean_text(self, text: str) -> str:
        """Clean tweet text for analysis"""
        # Remove URLs
        text = re.sub(r'http\\S+|www\\S+|https\\S+', '', text, flags=re.MULTILINE)
        # Remove excessive whitespace
        text = re.sub(r'\\s+', ' ', text)
        return text.strip()
    
    def _extract_tickers(self, text: str) -> List[str]:
        """Extract financial tickers from text"""
        tickers = set()
        
        for pattern in self.ticker_patterns:
            matches = re.findall(pattern, text.upper())
            for match in matches:
                # Clean ticker symbol
                ticker = match.replace('$', '').replace('#', '').strip()
                if len(ticker) >= 1 and len(ticker) <= 5:
                    tickers.add(ticker)
        
        return list(tickers)
    
    def _determine_financial_direction(self, text: str, tickers: List[str]) -> Optional[SentimentDirection]:
        """Determine bullish/bearish direction"""
        if not tickers:
            return SentimentDirection.NEUTRAL
            
        bullish_words = ['buy', 'bull', 'bullish', 'long', 'calls', 'moon', 'rocket', 'pump', 'up', 'rise']
        bearish_words = ['sell', 'bear', 'bearish', 'short', 'puts', 'crash', 'dump', 'down', 'fall']
        
        text_lower = text.lower()
        
        bullish_count = sum(1 for word in bullish_words if word in text_lower)
        bearish_count = sum(1 for word in bearish_words if word in text_lower)
        
        if bullish_count > bearish_count:
            return SentimentDirection.BULLISH
        elif bearish_count > bullish_count:
            return SentimentDirection.BEARISH
        else:
            return SentimentDirection.NEUTRAL

class DataOrganizerTool(BaseTool):
    name: str = "Data Structure Organizer"
    description: str = "Organizes and structures analyzed data into consistent format"
    
    def _run(self, raw_data: str, sentiment_data: str) -> str:
        """Organize raw data and sentiment analysis into structured format"""
        try:
            logger.info("Organizing data structure...")
            
            # Parse input data
            raw_data_parsed = json.loads(raw_data)
            sentiment_data_parsed = json.loads(sentiment_data)
            
            # Create organized structure
            organized_result = {
                "analysis_date": datetime.now().isoformat(),
                "total_users": len(raw_data_parsed.get('users', [])),
                "total_tweets": len(raw_data_parsed.get('tweets', [])),
                "users_analysis": [],
                "summary_statistics": {},
                "top_tickers": {}
            }
            
            # Group sentiment results by user
            tweets_by_user = {}
            sentiments_by_tweet = {s.get('text', ''): s for s in sentiment_data_parsed}
            
            for tweet in raw_data_parsed.get('tweets', []):
                author = tweet.get('author_username', '')
                if author not in tweets_by_user:
                    tweets_by_user[author] = []
                tweets_by_user[author].append(tweet)
            
            # Process each user
            all_tickers = {}
            all_sentiments = []
            
            for user_data in raw_data_parsed.get('users', []):
                username = user_data['username']
                user_tweets = tweets_by_user.get(username, [])
                user_sentiments = []
                
                for tweet in user_tweets:
                    tweet_text = tweet.get('text', '')
                    sentiment = sentiments_by_tweet.get(tweet_text, {})
                    if sentiment:
                        user_sentiments.append(sentiment)
                        all_sentiments.append(sentiment)
                        
                        # Collect tickers
                        for ticker in sentiment.get('tickers', []):
                            if ticker not in all_tickers:
                                all_tickers[ticker] = 0
                            all_tickers[ticker] += 1
                
                # Calculate user's overall sentiment
                if user_sentiments:
                    avg_compound = sum(s.get('compound_score', 0) for s in user_sentiments) / len(user_sentiments)
                    if avg_compound > 0.1:
                        overall_sentiment = "bullish"
                    elif avg_compound < -0.1:
                        overall_sentiment = "bearish"
                    else:
                        overall_sentiment = "neutral"
                else:
                    avg_compound = 0.0
                    overall_sentiment = "neutral"
                
                user_analysis = {
                    "user": user_data,
                    "tweets": user_tweets,
                    "sentiment_results": user_sentiments,
                    "overall_sentiment": overall_sentiment,
                    "avg_compound_score": avg_compound,
                    "financial_tickers": {}
                }
                
                organized_result["users_analysis"].append(user_analysis)
            
            # Calculate summary statistics
            if all_sentiments:
                organized_result["summary_statistics"] = {
                    "avg_positive_score": sum(s.get('positive_score', 0) for s in all_sentiments) / len(all_sentiments),
                    "avg_negative_score": sum(s.get('negative_score', 0) for s in all_sentiments) / len(all_sentiments),
                    "avg_compound_score": sum(s.get('compound_score', 0) for s in all_sentiments) / len(all_sentiments),
                    "bullish_tweets": len([s for s in all_sentiments if s.get('direction') == 'bullish']),
                    "bearish_tweets": len([s for s in all_sentiments if s.get('direction') == 'bearish']),
                    "neutral_tweets": len([s for s in all_sentiments if s.get('direction') == 'neutral'])
                }
            
            # Top tickers
            organized_result["top_tickers"] = dict(sorted(all_tickers.items(), key=lambda x: x[1], reverse=True)[:10])
            
            logger.info("Data organization completed successfully")
            return json.dumps(organized_result, default=str)
            
        except Exception as e:
            logger.error(f"Error organizing data: {str(e)}")
            return json.dumps({"error": str(e)})

class PDFReportGeneratorTool(BaseTool):
    name: str = "PDF Report Generator"
    description: str = "Generates comprehensive PDF reports with analysis results"
    
    def _run(self, organized_data: str) -> str:
        """Generate PDF report from organized data"""
        try:
            logger.info("Generating PDF report...")
            
            # For now, create a simple text report
            # In production, use reportlab for actual PDF generation
            data = json.loads(organized_data)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"twitter_sentiment_report_{timestamp}.txt"
            
            report_content = self._generate_report_content(data)
            
            with open(filename, 'w') as f:
                f.write(report_content)
            
            logger.info(f"Report generated: {filename}")
            return f"Report generated successfully: {filename}"
            
        except Exception as e:
            logger.error(f"Error generating report: {str(e)}")
            return f"Error generating report: {str(e)}"
    
    def _generate_report_content(self, data: Dict[str, Any]) -> str:
        """Generate comprehensive report content"""
        content = f"""
# Twitter Sentiment Analysis Report
Generated on: {data.get('analysis_date', 'Unknown')}

## Executive Summary
- Total Users Analyzed: {data.get('total_users', 0)}
- Total Tweets Processed: {data.get('total_tweets', 0)}
- Analysis Date: {data.get('analysis_date', 'Unknown')}

## Summary Statistics
"""
        
        stats = data.get('summary_statistics', {})
        if stats:
            content += f"""
- Average Positive Score: {stats.get('avg_positive_score', 0):.3f}
- Average Negative Score: {stats.get('avg_negative_score', 0):.3f}
- Average Compound Score: {stats.get('avg_compound_score', 0):.3f}
- Bullish Tweets: {stats.get('bullish_tweets', 0)}
- Bearish Tweets: {stats.get('bearish_tweets', 0)}
- Neutral Tweets: {stats.get('neutral_tweets', 0)}
"""
        
        # Top tickers section
        top_tickers = data.get('top_tickers', {})
        if top_tickers:
            content += "\\n## Top Mentioned Tickers\\n"
            for ticker, count in top_tickers.items():
                content += f"- {ticker}: {count} mentions\\n"
        
        # User analysis summary
        content += "\\n## User Analysis Summary\\n"
        users_analysis = data.get('users_analysis', [])
        for user_analysis in users_analysis[:10]:  # Top 10 users
            user = user_analysis.get('user', {})
            username = user.get('username', 'Unknown')
            sentiment = user_analysis.get('overall_sentiment', 'neutral')
            score = user_analysis.get('avg_compound_score', 0)
            
            content += f"\\n### @{username}\\n"
            content += f"- Overall Sentiment: {sentiment.title()}\\n"
            content += f"- Average Sentiment Score: {score:.3f}\\n"
            content += f"- Followers: {user.get('follower_count', 0):,}\\n"
        
        content += "\\n## Methodology\\n"
        content += """
This analysis used VADER sentiment analysis specifically tuned for social media content.
Financial tickers were extracted using pattern matching and NLP techniques.
Sentiment direction (bullish/bearish/neutral) was determined based on contextual analysis
of financial terminology surrounding ticker mentions.
"""
        
        return content
'''

with open('tools.py', 'w') as f:
    f.write(tools_code)

print("✅ Custom tools created")