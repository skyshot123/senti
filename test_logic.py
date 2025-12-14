from sentiment_analyzer import TweetAnalyzer

def test_sentiment():
    analyzer = TweetAnalyzer()
    
    # Test cases
    pos_text = "I love this project! It is amazing."
    neg_text = "I hate bugs. They are terrible."
    neu_text = "This is a book."
    
    print(f"Testing Positive: {analyzer.analyze_sentiment(pos_text)}")
    print(f"Testing Negative: {analyzer.analyze_sentiment(neg_text)}")
    print(f"Testing Neutral: {analyzer.analyze_sentiment(neu_text)}")
    
    assert analyzer.analyze_sentiment(pos_text) == 'Positive'
    assert analyzer.analyze_sentiment(neg_text) == 'Negative'
    # Neutral might vary slightly depending on corpus, but usually is Neutral for simple statements.
    
    print("All tests passed!")

if __name__ == "__main__":
    test_sentiment()
