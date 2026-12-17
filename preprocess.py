
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Download English stopwords
nltk.download("stopwords", quiet=True)

# Load stopwords
stop_words = set(stopwords.words("english"))
stop_words.difference_update(["no", "not", "nor"])

# Create stemmer
stemmer = PorterStemmer()


def preprocess_text(text):

    # Convert text into lowercase
    text = text.lower()

    # Remove punctuation and numbers
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # Split sentence into words
    words = text.split()

    # Remove stopwords and apply stemming
    words = [
        stemmer.stem(word)
        for word in words
        if word not in stop_words
    ]

    # Join words
    return " ".join(words)
