import re
def count_specific_word(text, search_word):
    count = 0
    words = text.split()

    for word in words:
        if word.lower() == search_word.lower():
            count += 1

    return count
def identify_most_common_word(text):
    words = text.split()

    if not words:
        return ""

    word_counts = {}

    for word in words:
        word = word.lower().strip(".,!?;:\"'()")

        if word:
            word_counts[word] = word_counts.get(word, 0) + 1

    if not word_counts:
        return ""

    most_common = max(word_counts, key=word_counts.get)

    return most_common
def calculate_average_word_length(text):
    words = re.findall(r"[A-Za-z0-9]+", text)

    if not words:
        return 0

    total_length = sum(len(word) for word in words)

    average = total_length / len(words)

    return float(average)
def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    return len(paragraphs)
def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.findall(r"[^.!?]+[.!?]+|[^.!?]+$", text.strip())

    return len(sentences)
article = """
Technology is changing the world.
Artificial intelligence is transforming businesses and education.

Many people are learning Python to develop useful applications.
Python is a popular programming language because it is easy to learn!
"""
search_word = input("Enter a word to search for: ")

print("Word occurrences:", count_specific_word(article, search_word))
print("Most common word:", identify_most_common_word(article))
print("Average word length:", calculate_average_word_length(article))
print("Number of paragraphs:", count_paragraphs(article))
print("Number of sentences:", count_sentences(article))