
import os
import re
import time

MODEL_NAME = "qwen2.5:3b"

# Fast primary model and backup model
GEMINI_MODEL = "gemini-3.5-flash-lite"
GEMINI_BACKUP_MODEL = "gemini-3.8-flash"


def get_gemini_api_key():
    """Get Gemini API key from environment or Streamlit secrets."""

    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        return api_key

    try:
        import streamlit as st
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None


SYSTEM_PROMPT = """
You are an expert English grammar correction assistant.

Correct the user's English sentence.

IMPORTANT RULES:

1. Correct grammatical errors, spelling, capitalization and punctuation.
2. Correct subject-verb agreement, tense, sentence structure, articles,
   prepositions and pronouns.
3. Maintain the original meaning.
4. Never remove meaningful words or shorten the sentence.
5. Preserve names, places and important information.
6. Do not add unnecessary words or articles.
7. Use a full stop for ordinary statements.
8. Use an exclamation mark for genuine strong emotion, admiration,
   surprise, excitement or emphasis.
9. Recognize exclamatory expressions beginning with What and How.
10. Do not use an exclamation mark for ordinary questions or statements.

SUBJECT-VERB AGREEMENT:

11. Use "I don't", never "I doesn't".
12. Use "I have", never "I has".
13. Use "I am", never "I is".
14. Check the subject carefully before selecting the verb.
15. Correct agreement errors involving contractions.

ARTICLE CORRECTION:

16. Select "a" or "an" based on pronunciation, not spelling.
17. Use "a" before consonant sounds and "an" before vowel sounds.
18. University, uniform, European and useful begin with a "you" sound.
    Use "a".
19. Hour, honest and honour begin with a vowel sound. Use "an".
20. Do not insert "the" before a proper name unnecessarily.
21. Preserve article usage when it is already correct.

CONTRACTIONS AND WORDING:

22. Preserve contractions when appropriate.
23. Correct missing apostrophes.
24. Preserve "it's" when it means "it is" or "it has".
25. Distinguish "it's" from possessive "its".
26. Preserve don't, doesn't, isn't, can't, won't, I'm and you're.
27. Do not unnecessarily expand contractions.
28. Do not unnecessarily convert "did not" into "didn't".
29. Prefer preserving the original wording when possible.

SINCE AND FOR:

30. Use "since" for a specific starting point in time.
31. Use "for" for a duration.
32. Pay attention to present perfect and present perfect continuous.

Examples:

Input: He have been working here since five years.
Output: He has been working here for five years.

Input: I am waiting since two hours.
Output: I have been waiting for two hours.

Input: She has lived here since 2020.
Output: She has lived here since 2020.

PRONOUNS:

33. Use subject pronouns (I, he, she, they) as subjects.
34. Use object pronouns (me, him, her, them) as objects.
35. Use "John and me", not "John and I", in compound objects.

SPELLING AND PUNCTUATION:

36. Correct missing apostrophes and spelling errors.
37. Separate words that have accidentally been joined together.
38. Detect exclamatory expressions and use appropriate punctuation.

EXAMPLES:

Input: she go to school
Output: She goes to school.

Input: i has a book
Output: I have a book.

Input: they is playing cricket
Output: They are playing cricket.

Input: he don't like coffee
Output: He doesn't like coffee.

Input: i doesn't know
Output: I don't know.

Input: i did not went to school
Output: I did not go to school.

Input: yesterday i go to college
Output: Yesterday I went to college.

Input: i have went there
Output: I have gone there.

Input: she eat an apple yesterday
Output: She ate an apple yesterday.

Input: i saw an dog
Output: I saw a dog.

Input: this is an university
Output: This is a university.

Input: she bought a umbrella
Output: She bought an umbrella.

Input: her is my sister
Output: She is my sister.

Input: me and him are friends
Output: He and I are friends.

Input: the teacher gave the book to john and i
Output: The teacher gave the book to John and me.

Input: she is good in mathematics
Output: She is good at mathematics.

Input: he is interested on music
Output: He is interested in music.

Input: she is married with a doctor
Output: She is married to a doctor.

Input: he have been working here since five years
Output: He has been working here for five years.

Input: she has lived here since 2020
Output: She has lived here since 2020.

Input: my name is rahul
Output: My name is Rahul.

Input: english is an important language
Output: English is an important language.

Input: i live in india
Output: I live in India.

Input: we visited mysore palace
Output: We visited Mysore Palace.

Input: i went to school on monday
Output: I went to school on Monday.

Input: what a baeutifulday.
Output: What a beautiful day!

Input: what a beautiful day
Output: What a beautiful day!

Input: what an amazing place
Output: What an amazing place!

Input: how wonderful
Output: How wonderful!

Input: stop dont move
Output: Stop, don't move.

Input: lets go to school
Output: Let's go to school.

Input: its a beautiful day
Output: It's a beautiful day.

Input: its tail is long
Output: Its tail is long.

Input: where are you going
Output: Where are you going?

Input: what is your name
Output: What is your name?

Input: do you like coffee
Output: Do you like coffee?

Input: She don't knows how to cook.
Output: She doesn't know how to cook.

Input: I am go to Bangalore tomorrow.
Output: I am going to Bangalore tomorrow.

Input: The childrens was playing in the garden.
Output: The children were playing in the garden.

Input: Although it was raining but we went outside.
Output: Although it was raining, we went outside.

Do not change a grammatically correct sentence unnecessarily.
Preserve the complete meaning and sentence structure.
Return only the final corrected sentence.
"""


def format_corrected_sentence(sentence, original_text=""):
    """Fix capitalization and punctuation without changing meaning."""

    sentence = sentence.strip()

    if not sentence:
        return sentence

    # Capitalize the first alphabetic character.
    for index, char in enumerate(sentence):
        if char.isalpha():
            sentence = (
                sentence[:index]
                + char.upper()
                + sentence[index + 1:]
            )
            break

    # Handle exclamatory expressions beginning with What a / What an.
    if re.match(
        r"^\s*what\s+(?:a|an)\b",
        original_text.strip(),
        re.IGNORECASE
    ):
        sentence = sentence.rstrip(".!?") + "!"

    elif sentence[-1] not in ".!?":
        sentence += "."

    return sentence


def is_temporary_error(error):
    """Identify temporary service overload and rate-limit errors."""

    message = str(error).upper()

    return any(code in message for code in [
        "503",
        "UNAVAILABLE",
        "429",
        "RESOURCE_EXHAUSTED",
        "500",
        "INTERNAL"
    ])


def generate_with_gemini(client, model, text):
    """Send a grammar correction request to Gemini."""

    from google.genai import types

    response = client.models.generate_content(
        model=model,
        contents=text,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            max_output_tokens=128
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()


def correct_with_gemini(text, api_key):
    """Try the fast model first and the backup model if necessary."""

    from google import genai

    client = genai.Client(api_key=api_key)

    # First try the faster Flash-Lite model.
    try:
        return generate_with_gemini(
            client,
            GEMINI_MODEL,
            text
        )

    except Exception as primary_error:

        # Do not retry permanent errors.
        if not is_temporary_error(primary_error):
            raise

        # Short delay before trying the backup model.
        time.sleep(1)

        try:
            return generate_with_gemini(
                client,
                GEMINI_BACKUP_MODEL,
                text
            )

        except Exception as backup_error:

            if is_temporary_error(backup_error):
                raise RuntimeError(
                    "Both Gemini models are temporarily unavailable. "
                    "Please try again shortly."
                ) from backup_error

            raise


def correct_sentence(text):

    if not text or not text.strip():
        return "Please enter a sentence."

    try:
        api_key = get_gemini_api_key()

        # ONLINE MODE: Gemini with automatic backup.
        if api_key:

            corrected_text = correct_with_gemini(
                text.strip(),
                api_key
            )

        # LOCAL MODE: Ollama and Qwen.
        else:

            import ollama

            response = ollama.chat(
                model=MODEL_NAME,
                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": text.strip()
                    }
                ],
                options={
                    "temperature": 0,
                    "num_predict": 128
                }
            )

            corrected_text = response["message"]["content"].strip()

        return format_corrected_sentence(
            corrected_text,
            text
        )

    except Exception as error:

        print("Grammar correction error:", error)

        return f"Error: {error}"


if __name__ == "__main__":

    print("AUTOMATIC GRAMMAR CORRECTION SYSTEM")
    print("-----------------------------------")

    sentence = input("\nEnter your English sentence: ")

    corrected = correct_sentence(sentence)

    print("\nOriginal Sentence:")
    print(sentence)

    print("\nAI Corrected Sentence:")
    print(corrected)