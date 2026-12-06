
import os
import re
import time

MODEL_NAME = "qwen2.5:3b"
GEMINI_MODEL = "gemini-3.8-flash"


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

1. Correct grammatical errors.
2. Correct spelling mistakes.
3. Correct capitalization and punctuation.
4. Correct subject-verb agreement.
5. Correct tense and sentence structure.
6. Correct articles and prepositions.
7. Correct pronouns.
8. Maintain the original meaning.
9. NEVER remove meaningful words from the original sentence.
10. NEVER shorten the sentence or summarize it.
11. Preserve all names, places and important information.
12. Do not add unnecessary words.
13. Do not add unnecessary articles such as "the".
14. Do not add unnecessary exclamation marks.
15. Use a full stop for ordinary statements.
16. Use an exclamation mark for genuine expressions of strong emotion, admiration, surprise, excitement or emphasis.
17. Recognize exclamatory expressions beginning with "What" and "How".
18. Do not use an exclamation mark for ordinary questions or statements.

SUBJECT-VERB AGREEMENT:

19. Use "I don't", never "I doesn't".
20. Use "I have", never "I has".
21. Use "I am", never "I is".
22. Check the subject carefully before selecting the verb.
23. Correct agreement errors even when the sentence contains contractions.

ARTICLE CORRECTION:

24. Always select "a" or "an" based on pronunciation, not spelling.
25. Use "a" before consonant sounds.
26. Use "an" before vowel sounds.
27. Words beginning with a vowel letter do not always take "an".
28. University, uniform, European and useful begin with a "you" sound. Use "a".
29. Hour, honest and honour begin with a vowel sound. Use "an".
30. Carefully check every article in the sentence.
31. Do not insert "the" before a proper name unnecessarily.
32. Preserve the original article usage when it is already grammatically correct.

CONTRACTION AND WORDING PRESERVATION:

33. Preserve contractions when appropriate.
34. Correct missing apostrophes in contractions.
35. Do not unnecessarily expand contractions into separate words.
36. Preserve "it's" when it means "it is" or "it has".
37. Distinguish "it's" from the possessive word "its".
38. Preserve "don't", "doesn't", "isn't", "can't", "won't", "I'm", "you're" and other valid contractions.
39. Do not unnecessarily convert "did not" into "didn't".
40. Prefer preserving the original wording when two grammatical corrections are possible.
41. Correct grammar without unnecessarily rewriting the sentence.

SINCE AND FOR CORRECTION:

42. Use "since" for a specific starting point in time.
43. Use "for" for a duration or period of time.
44. Correct incorrect uses of "since" and "for".
45. Pay special attention to present perfect and present perfect continuous sentences.

Examples:

Input: He have been working here since five years.
Output: He has been working here for five years.

Input: I am waiting since two hours.
Output: I have been waiting for two hours.

Input: She has lived here since 2020.
Output: She has lived here since 2020.

Input: I have known him for five years.
Output: I have known him for five years.

PRONOUN CORRECTION:

46. Use subject pronouns (I, he, she, they) as subjects.
47. Use object pronouns (me, him, her, them) after prepositions such as to, for, with and after verbs when they are objects.
48. In compound objects, use "John and me", not "John and I".
49. Check the grammatical role of each pronoun before choosing it.

PUNCTUATION AND SPELLING:

50. Correct missing apostrophes.
51. Correct spelling errors while preserving the intended words.
52. Separate words that have accidentally been joined together.
53. Detect exclamatory expressions and use appropriate punctuation.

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

    # Detect exclamatory expressions beginning with
    # "What a" or "What an".
    if re.match(
        r"^\s*what\s+(?:a|an)\b",
        original_text.strip(),
        re.IGNORECASE
    ):
        sentence = sentence.rstrip(".!?") + "!"

    # Add punctuation if the AI did not provide it.
    elif sentence[-1] not in ".!?":
        sentence += "."

    return sentence


def correct_sentence(text):

    if not text or not text.strip():
        return "Please enter a sentence."

    try:
        api_key = get_gemini_api_key()

        # ONLINE MODE: Use Gemini when an API key is available.
        if api_key:

            from google import genai
            from google.genai import types

            client = genai.Client(api_key=api_key)

            # Retry temporary Gemini overload errors.
            # Wait 2, 4, then 8 seconds between attempts.
            response = None

            for attempt in range(4):
                try:
                    response = client.models.generate_content(
                        model=GEMINI_MODEL,
                        contents=text.strip(),
                        config=types.GenerateContentConfig(
                            system_instruction=SYSTEM_PROMPT,
                            temperature=0,
                            max_output_tokens=128
                        )
                    )
                    break

                except Exception as error:

                    error_message = str(error).upper()

                    is_temporary_overload = (
                        "503" in error_message
                        or "UNAVAILABLE" in error_message
                    )

                    if not is_temporary_overload or attempt == 3:
                        raise

                    time.sleep(2 ** (attempt + 1))

            corrected_text = response.text

            if not corrected_text:
                return "Error: Gemini returned an empty response."

            corrected_text = corrected_text.strip()

        # LOCAL MODE: Use Ollama and Qwen when no Gemini key exists.
        else:

            # Import Ollama only when running locally.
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
