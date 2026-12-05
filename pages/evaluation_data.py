import streamlit as st
import pandas as pd


# ==========================================
# GRAMMAR AI - 50 SENTENCE EVALUATION DATASET
# ==========================================

test_data = [

    # 1. Subject-Verb Agreement (8)
    {
        "category": "Subject-Verb Agreement",
        "input": "she go to school",
        "expected": "She goes to school."
    },
    {
        "category": "Subject-Verb Agreement",
        "input": "they is playing cricket",
        "expected": "They are playing cricket."
    },
    {
        "category": "Subject-Verb Agreement",
        "input": "he don't like coffee",
        "expected": "He doesn't like coffee."
    },
    {
        "category": "Subject-Verb Agreement",
        "input": "she have two brothers",
        "expected": "She has two brothers."
    },
    {
        "category": "Subject-Verb Agreement",
        "input": "i has a book",
        "expected": "I have a book."
    },
    {
        "category": "Subject-Verb Agreement",
        "input": "the boys plays football",
        "expected": "The boys play football."
    },
    {
        "category": "Subject-Verb Agreement",
        "input": "my mother cook food",
        "expected": "My mother cooks food."
    },
    {
        "category": "Subject-Verb Agreement",
        "input": "we was happy",
        "expected": "We were happy."
    },

    # 2. Tense Errors (7)
    {
        "category": "Tense Errors",
        "input": "yesterday i go to college",
        "expected": "Yesterday I went to college."
    },
    {
        "category": "Tense Errors",
        "input": "she eat an apple yesterday",
        "expected": "She ate an apple yesterday."
    },
    {
        "category": "Tense Errors",
        "input": "i am study now",
        "expected": "I am studying now."
    },
    {
        "category": "Tense Errors",
        "input": "he will went tomorrow",
        "expected": "He will go tomorrow."
    },
    {
        "category": "Tense Errors",
        "input": "they have saw the movie",
        "expected": "They have seen the movie."
    },
    {
        "category": "Tense Errors",
        "input": "i did not went there",
        "expected": "I did not go there."
    },
    {
        "category": "Tense Errors",
        "input": "she was cook dinner",
        "expected": "She was cooking dinner."
    },

    # 3. Articles (6)
    {
        "category": "Articles",
        "input": "i am an student",
        "expected": "I am a student."
    },
    {
        "category": "Articles",
        "input": "he bought a apple",
        "expected": "He bought an apple."
    },
    {
        "category": "Articles",
        "input": "she is teacher",
        "expected": "She is a teacher."
    },
    {
        "category": "Articles",
        "input": "sun rises in east",
        "expected": "The sun rises in the east."
    },
    {
        "category": "Articles",
        "input": "i saw an dog",
        "expected": "I saw a dog."
    },
    {
        "category": "Articles",
        "input": "this is a interesting book",
        "expected": "This is an interesting book."
    },

    # 4. Prepositions (6)
    {
        "category": "Prepositions",
        "input": "she is good in mathematics",
        "expected": "She is good at mathematics."
    },
    {
        "category": "Prepositions",
        "input": "he is interested on music",
        "expected": "He is interested in music."
    },
    {
        "category": "Prepositions",
        "input": "i am waiting since two hours",
        "expected": "I have been waiting for two hours."
    },
    {
        "category": "Prepositions",
        "input": "the book is in the table",
        "expected": "The book is on the table."
    },
    {
        "category": "Prepositions",
        "input": "she depends of her parents",
        "expected": "She depends on her parents."
    },
    {
        "category": "Prepositions",
        "input": "he arrived to the station",
        "expected": "He arrived at the station."
    },

    # 5. Pronouns (5)
    {
        "category": "Pronouns",
        "input": "her is my sister",
        "expected": "She is my sister."
    },
    {
        "category": "Pronouns",
        "input": "me and him are friends",
        "expected": "He and I are friends."
    },
    {
        "category": "Pronouns",
        "input": "this book is her's",
        "expected": "This book is hers."
    },
    {
        "category": "Pronouns",
        "input": "them are my classmates",
        "expected": "They are my classmates."
    },
    {
        "category": "Pronouns",
        "input": "the teacher gave the book to john and i",
        "expected": "The teacher gave the book to John and me."
    },

    # 6. Spelling Errors (6)
    {
        "category": "Spelling",
        "input": "i recieved your message",
        "expected": "I received your message."
    },
    {
        "category": "Spelling",
        "input": "she is definately coming",
        "expected": "She is definitely coming."
    },
    {
        "category": "Spelling",
        "input": "he forgot the adress",
        "expected": "He forgot the address."
    },
    {
        "category": "Spelling",
        "input": "this is a beautifull place",
        "expected": "This is a beautiful place."
    },
    {
        "category": "Spelling",
        "input": "i need to seperate these items",
        "expected": "I need to separate these items."
    },
    {
        "category": "Spelling",
        "input": "we should protect the enviroment",
        "expected": "We should protect the environment."
    },

    # 7. Capitalization (6)
    {
        "category": "Capitalization",
        "input": "india is my country",
        "expected": "India is my country."
    },
    {
        "category": "Capitalization",
        "input": "i live in karnataka",
        "expected": "I live in Karnataka."
    },
    {
        "category": "Capitalization",
        "input": "my name is rahul",
        "expected": "My name is Rahul."
    },
    {
        "category": "Capitalization",
        "input": "monday is my exam",
        "expected": "Monday is my exam."
    },
    {
        "category": "Capitalization",
        "input": "we visited mysore palace",
        "expected": "We visited Mysore Palace."
    },
    {
        "category": "Capitalization",
        "input": "english is an important language",
        "expected": "English is an important language."
    },

    # 8. Punctuation (6)
    {
        "category": "Punctuation",
        "input": "how are you",
        "expected": "How are you?"
    },
    {
        "category": "Punctuation",
        "input": "what a beautiful day",
        "expected": "What a beautiful day!"
    },
    {
        "category": "Punctuation",
        "input": "i bought apples bananas and oranges",
        "expected": "I bought apples, bananas, and oranges."
    },
    {
        "category": "Punctuation",
        "input": "hello how are you",
        "expected": "Hello, how are you?"
    },
    {
        "category": "Punctuation",
        "input": "stop dont move",
        "expected": "Stop, don't move."
    },
    {
        "category": "Punctuation",
        "input": "my favourite subjects are maths science and english",
        "expected": "My favourite subjects are maths, science, and English."
    }
]


# ==========================================
# VERIFY DATASET
# ==========================================

assert len(test_data) == 50, "Dataset must contain 50 test cases."

df = pd.DataFrame(test_data)

df.insert(0, "Test", range(1, len(df) + 1))


# ==========================================
# PAGE TITLE
# ==========================================

st.title("Grammar AI - Evaluation Dataset")

st.write(
    "Explore the 50 test sentences used to evaluate "
    "the Automatic Grammar Correction System."
)

st.divider()


# ==========================================
# DATASET OVERVIEW
# ==========================================

st.subheader("Dataset Overview")

total_tests = len(df)
total_categories = df["category"].nunique()

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Test Cases", total_tests)

with col2:
    st.metric("Grammar Categories", total_categories)

st.divider()


# ==========================================
# CATEGORY-WISE STATISTICS
# ==========================================

st.subheader("Category-wise Test Cases")

category_counts = (
    df["category"]
    .value_counts(sort=False)
    .rename_axis("Category")
    .reset_index(name="Test Cases")
)

col1, col2 = st.columns([2, 1])

with col1:
    st.bar_chart(
        category_counts.set_index("Category")
    )

with col2:
    st.dataframe(
        category_counts,
        width="stretch",
        hide_index=True
    )

st.divider()


# ==========================================
# DISPLAY ALL EVALUATION SENTENCES
# ==========================================

st.subheader("All 50 Evaluation Sentences")

# Category filter
categories = ["All Categories"] + category_counts["Category"].tolist()

selected_category = st.selectbox(
    "Select Grammar Category",
    categories
)

filtered_df = df.copy()

if selected_category != "All Categories":
    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]


# Search functionality
search_text = st.text_input(
    "Search for a sentence",
    placeholder="Enter a word or sentence..."
)

if search_text:
    mask = (
        filtered_df["input"].str.contains(
            search_text,
            case=False,
            regex=False,
            na=False
        )
        |
        filtered_df["expected"].str.contains(
            search_text,
            case=False,
            regex=False,
            na=False
        )
    )

    filtered_df = filtered_df[mask]


# Display filtered dataset
st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True,
    height=500
)

st.caption(
    f"Showing {len(filtered_df)} of {total_tests} test cases."
)

st.divider()


# ==========================================
# DOWNLOAD DATASET
# ==========================================

st.subheader("Download Evaluation Dataset")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Evaluation Dataset (CSV)",
    data=csv_data,
    file_name="grammar_ai_evaluation_dataset.csv",
    mime="text/csv"
)


# ==========================================
# SUCCESS MESSAGE
# ==========================================

st.success(
    "Evaluation dataset loaded successfully! "
    "All 50 test cases are available."
)