from collections import Counter
import string

def analyze_text(text):
    cleaned_text = text.lower()

    for symbol in string.punctuation:
        cleaned_text = cleaned_text.replace(symbol, "")

    words = cleaned_text.split()

    if not words:
        print("No text available!")
        return

    frequency = Counter(words)

    print("\n--- TEXT ANALYSIS REPORT ---")
    print("Total Words:", len(words))
    print("Total Characters:", len(text))
    print("Unique Words:", len(set(words)))
    print("Most Used Word:", frequency.most_common(1)[0][0])

    average_length = sum(len(word) for word in words) / len(words)

    print("Average Word Length:", round(average_length, 2))


user_text = input("Enter your text: ")
analyze_text(user_text)
