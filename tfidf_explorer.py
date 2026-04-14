# Title: Word Importance Explorer
# Description: Uses TF-IDF to find important words

from sklearn.feature_extraction.text import TfidfVectorizer

def main():
    documents = [
        "Artificial intelligence is transforming the world",
        "Machine learning is a part of artificial intelligence",
        "Deep learning improves AI performance",
        "AI is used in healthcare and finance",
        "Technology is evolving rapidly with AI"
    ]

    vectorizer = TfidfVectorizer(stop_words='english')
    X = vectorizer.fit_transform(documents)

    feature_names = vectorizer.get_feature_names_out()

    for i, doc in enumerate(documents):
        print(f"\nDocument {i+1}:")
        scores = X[i].toarray()[0]

        word_scores = list(zip(feature_names, scores))
        sorted_words = sorted(word_scores, key=lambda x: x[1], reverse=True)

        print("Top Keywords:", [word for word, score in sorted_words[:3]])

if __name__ == "__main__":
    main()