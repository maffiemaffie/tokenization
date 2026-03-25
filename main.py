# 🧠 Your Task: Tokenize the story from 'story.txt' using NLTK's sent_tokenize and word_tokenize functions

# Make sure required NLTK resources are available
import nltk
nltk.download('punkt_tab')

# 1. Open and read the story text
import re
story = None
with open("./story.txt", 'r') as file:
    story = file.read()

# 2. (Optional) Remove any unwanted characters using re.sub
# For example: remove extra whitespace or punctuation symbols
def remove_noise(noisy_text: str) -> str:
    # flatten the string
    noisy_text = noisy_text.lower()

    # remove html tags
    noisy_text = re.sub(r"</?\w+>", "", noisy_text)

    # remove urls
    noisy_text = re.sub(r"https?://", "", noisy_text)
    
    # remove hashtags
    noisy_text = re.sub(r"#\w+\s", "", noisy_text)

    # remove weird punctuation
    noisy_text = re.sub(r"\s*[?!.]+", ". ", noisy_text)

    # remove special characters
    noisy_text = re.sub(r"[^A-Za-z\s\.]", "", noisy_text)

    # remove extra whitespace
    noisy_text = re.sub(r"\s+", " ", noisy_text)

    return noisy_text


clean_story = remove_noise(story)  # Keep common sentence characters

# 3. Tokenize the story into sentences
from nltk.tokenize import sent_tokenize

sentences = sent_tokenize(clean_story)

# 4. Tokenize the story into words
from nltk.tokenize import word_tokenize

words = [word_tokenize(sentence) for sentence in sentences]

# 5. Print results
print("=== Sentences ===")
print(sentences)
print("\n=== Words ===")
print(words)
