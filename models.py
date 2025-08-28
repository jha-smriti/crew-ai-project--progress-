from pydantic import BaseModel, Field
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
