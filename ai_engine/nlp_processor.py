
import re

# Common English stopwords
STOPWORDS = {
    "i", "me", "my", "mine", "the", "a", "an",
    "is", "am", "are", "was", "were", "did",
    "do", "does", "have", "has", "had",
    "where", "what", "when", "how", "can",
    "you", "your", "please", "in", "on", "at",
    "to", "of", "and", "but"
}


def preprocess_text(text):

    # 1. Convert text into lowercase
    text = text.lower()

    # 2. Remove special characters
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # 3. Tokenization
    words = text.split()

    # 4. Remove stopwords
    filtered_words = [
        word for word in words
        if word not in STOPWORDS
    ]

    # 5. Join words
    processed_text = " ".join(filtered_words)

    return processed_text


if __name__ == "__main__":

    sentence = input("Enter your question: ")

    result = preprocess_text(sentence)

    print("Original Text:", sentence)
    print("Processed Text:", result)
