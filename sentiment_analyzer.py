from textblob import TextBlob
import pandas as pd
import re

class TweetAnalyzer:
    """
    Class for analyzing sentiment of tweets/text.
    """
    
    def clean_text(self, text):
        """
        Utility function to clean text by removing links, special characters
        using simple regex statements.
        """
        if not isinstance(text, str):
            return ""
        return ' '.join(re.sub(r"(@[A-Za-z0-9]+)|([^0-9A-Za-z \t])|(\w+:\/\/\S+)", " ", text).split())

    def analyze_sentiment(self, text):
        """
        Utility function to classify sentiment of passed tweet
        using textblob's sentiment method
        """
        analysis = TextBlob(self.clean_text(text))
        
        if analysis.sentiment.polarity > 0:
            return 'Positive'
        elif analysis.sentiment.polarity == 0:
            return 'Neutral'
        else:
            return 'Negative'

    def get_polarity(self, text):
        return TextBlob(self.clean_text(text)).sentiment.polarity

    def get_subjectivity(self, text):
        return TextBlob(self.clean_text(text)).sentiment.subjectivity

    def analyze_dataframe(self, df, column_name):
        """
        Analyzes a pandas Dataframe column and adds a 'Sentiment' column
        """
        df['Cleaned_Text'] = df[column_name].apply(self.clean_text)
        df['Sentiment'] = df[column_name].apply(self.analyze_sentiment)
        return df
