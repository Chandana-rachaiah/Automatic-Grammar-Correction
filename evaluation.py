
from ai_corrector import correct_sentence
import string

# ==========================================
# GRAMMAR AI - 50 TEST CASES
# ==========================================

test_data = [

    # 1. Subject-Verb Agreement
    {"input": "she go to school", "expected": "She goes to school."},
    {"input": "i has a book", "expected": "I have a book."},
    {"input": "they is playing cricket", "expected": "They are playing cricket."},
    {"input": "he don't like coffee", "expected": "He doesn't like coffee."},
    {"input": "she have two brothers", "expected": "She has two brothers."},
    {"input": "the dogs runs fast", "expected": "The dogs run fast."},
    {"input": "my brother like music", "expected": "My brother likes music."},
    {"input": "i doesn't know", "expected": "I don't know."},
    {"input": "we was happy", "expected": "We were happy."},
    {"input": "he play football every day", "expected": "He plays football every day."},

    # 2. Tense Correction
    {"input": "yesterday i go to college", "expected": "Yesterday I went to college."},
    {"input": "i have went there", "expected": "I have gone there."},
    {"input": "she eat an apple yesterday", "expected": "She ate an apple yesterday."},
    {"input": "he is play cricket", "expected": "He is playing cricket."},
    {"input": "they was watching television", "expected": "They were watching television."},
    {"input": "i did not went to school", "expected": "I did not go to school."},
    {"input": "she write a letter yesterday", "expected": "She wrote a letter yesterday."},
    {"input": "we has completed the work", "expected": "We have completed the work."},

    # 3. Articles
    {"input": "i am an student", "expected": "I am a student."},
    {"input": "i saw an dog", "expected": "I saw a dog."},
    {"input": "she bought a umbrella", "expected": "She bought an umbrella."},
    {"input": "he is a engineer", "expected": "He is an engineer."},
    {"input": "this is an university", "expected": "This is a university."},
    {"input": "i ate a apple", "expected": "I ate an apple."},

    # 4. Pronouns
    {"input": "her is my sister", "expected": "She is my sister."},
    {"input": "me and him are friends", "expected": "He and I are friends."},
    {"input": "the teacher gave the book to john and i",
     "expected": "The teacher gave the book to John and me."},
    {"input": "him is my best friend", "expected": "He is my best friend."},

    # 5. Prepositions
    {"input": "she is good in mathematics", "expected": "She is good at mathematics."},
    {"input": "i am waiting since two hours", "expected": "I have been waiting for two hours."},
    {"input": "he is interested on music", "expected": "He is interested in music."},
    {"input": "she is married with a doctor", "expected": "She is married to a doctor."},
    {"input": "i am afraid from dogs", "expected": "I am afraid of dogs."},
    {"input": "he depends of his parents", "expected": "He depends on his parents."},

    # 6. Spelling and Capitalization
    {"input": "my name is rahul", "expected": "My name is Rahul."},
    {"input": "english is an important language", "expected": "English is an important language."},
    {"input": "i live in india", "expected": "I live in India."},
    {"input": "we visited mysore palace", "expected": "We visited Mysore Palace."},
    {"input": "i went to school on monday", "expected": "I went to school on Monday."},
    {"input": "what a baeutifulday.", "expected": "What a beautiful day!"},

    # 7. Punctuation and Exclamatory Sentences
    {"input": "what a beautiful day", "expected": "What a beautiful day!"},
    {"input": "what an amazing place", "expected": "What an amazing place!"},
    {"input": "how wonderful", "expected": "How wonderful!"},
    {"input": "stop dont move", "expected": "Stop, don't move."},
    {"input": "lets go to school", "expected": "Let's go to school."},
    {"input": "its a beautiful day", "expected": "It's a beautiful day."},

    # 8. Questions and Statements
    {"input": "where are you going", "expected": "Where are you going?"},
    {"input": "what is your name", "expected": "What is your name?"},
    {"input": "do you like coffee", "expected": "Do you like coffee?"},
    {"input": "i am very happy today", "expected": "I am very happy today."},

]


# ==========================================
# TEXT NORMALIZATION
# ==========================================

# Strict comparison: preserves capitalization and punctuation
def normalize(text):
    return " ".join(text.strip().split())


# Comparison ignoring capitalization and punctuation
def normalize_without_punctuation(text):
    text = text.lower()

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    return " ".join(text.split())


# ==========================================
# MODEL EVALUATION
# ==========================================

def evaluate_model():

    total = len(test_data)

    strict_passed = 0
    punctuation_passed = 0
    error_count = 0

    print("\n======================================")
    print(" GRAMMAR AI - PERFORMANCE EVALUATION")
    print("======================================")

    for index, test in enumerate(test_data, start=1):

        original = test["input"]
        expected = test["expected"]

        print(f"\nTest {index}/{total}")
        print("Input:", original)

        actual = correct_sentence(original)

        print("Expected:", expected)
        print("AI Output:", actual)

        if actual.startswith("Error:"):
            print("Result: ERROR")
            error_count += 1
            continue

        # Strict comparison
        if normalize(actual) == normalize(expected):
            print("Strict Match: PASS")
            strict_passed += 1
        else:
            print("Strict Match: FAIL")

        # Punctuation-insensitive comparison
        if (
            normalize_without_punctuation(actual)
            == normalize_without_punctuation(expected)
        ):
            print("Punctuation-insensitive Match: PASS")
            punctuation_passed += 1
        else:
            print("Punctuation-insensitive Match: FAIL")

    # Calculate scores
    strict_score = (strict_passed / total) * 100
    punctuation_score = (punctuation_passed / total) * 100

    print("\n======================================")
    print(" EVALUATION SUMMARY")
    print("======================================")

    print("Total Test Cases:", total)
    print("Successful AI Responses:", total - error_count)
    print("AI Errors:", error_count)

    print("\nStrict Exact Matches:", strict_passed)
    print(f"Strict Exact-Match Score: {strict_score:.2f}%")

    print(
        "\nPunctuation-insensitive Matches:",
        punctuation_passed
    )

    print(
        f"Punctuation-insensitive Score: "
        f"{punctuation_score:.2f}%"
    )

    print("\nEvaluation completed!")


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":
    evaluate_model()