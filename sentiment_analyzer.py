# Title: Movie Review Analyzer
# Description: Simple sentiment analysis

from textblob import TextBlob

def analyze(review):
    polarity = TextBlob(review).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

def main():
    reviews = [
        "The movie was amazing and fantastic",
        "I hated the film, it was boring",
        "It was okay, not great",
        "Excellent acting and storyline",
        "Worst movie ever"
    ]

    for r in reviews:
        print(f"\nReview: {r}")
        print("Sentiment:", analyze(r))

if __name__ == "__main__":
    main()