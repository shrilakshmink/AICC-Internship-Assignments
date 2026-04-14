import re
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

nltk.download('punkt')
nltk.download('stopwords')

def normalize_repeated_chars(word):
    # reduce 3+ repeated chars → 2 chars
    return re.sub(r'(.)\1{2,}', r'\1\1', word)

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))

    words = word_tokenize(text)
    stop_words = set(stopwords.words('english'))

    cleaned = []
    for word in words:
        word = normalize_repeated_chars(word)

        # handle omg variations
        if word.startswith("omg"):
            cleaned.extend(["oh", "my", "god"])
            continue

        if word not in stop_words:
            cleaned.append(word)

    return " ".join(cleaned)

def main():
    text = input("Enter text: ")
    print("Cleaned Text:", clean_text(text))

if __name__ == "__main__":
    main()