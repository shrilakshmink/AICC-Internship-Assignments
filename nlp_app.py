# Title: NLP Mini App - Keyword Extractor
# Description: Extracts important keywords from a sentence

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# download once
nltk.download('punkt')
nltk.download('stopwords')

def extract_keywords(text):
    words = word_tokenize(text.lower())
    stop_words = set(stopwords.words('english'))

    keywords = [word for word in words if word.isalnum() and word not in stop_words]
    return keywords

def main():
    text = input("Enter a sentence: ")
    keywords = extract_keywords(text)
    print("Keywords:", keywords)

if __name__ == "__main__":
    main()