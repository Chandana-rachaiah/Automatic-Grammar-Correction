
import streamlit as st
from datetime import datetime

from ai_corrector import correct_sentence


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="GrammarAI | Grammar Correction",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =====================================================
# SESSION STATE
# =====================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "original_text" not in st.session_state:
    st.session_state.original_text = ""

if "corrected_text" not in st.session_state:
    st.session_state.corrected_text = ""

if "error_message" not in st.session_state:
    st.session_state.error_message = ""

if "grammar_input" not in st.session_state:
    st.session_state.grammar_input = ""


# =====================================================
# CLEAR INPUT FUNCTION
# =====================================================

def clear_input():
    st.session_state.grammar_input = ""


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #f5f7fb;
    color: #172033;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

footer {
    visibility: hidden;
}

/* Navigation */

.navbar {
    background: #ffffff;
    padding: 18px 25px;
    border: 1px solid #e6eaf0;
    border-radius: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 35px;
}

.brand {
    font-size: 21px;
    font-weight: 800;
    color: #172b4d;
}

.brand span {
    color: #3568c0;
}

.nav-label {
    color: #64748b;
    font-size: 13px;
    font-weight: 500;
}

/* Hero */

.hero {
    background: #172b4d;
    padding: 30px 38px;
    border-radius: 16px;
    margin-bottom: 30px;
}

.hero-tag {
    display: inline-block;
    background: #263e63;
    color: #c9dcff;
    padding: 7px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1px;
}

.hero h1 {
    color: white !important;
    font-size: 34px;
    font-weight: 800;
    margin: 18px 0 10px 0;
}

.hero p {
    color: #d0dbea !important;
    font-size: 15px;
    line-height: 1.7;
    max-width: 650px;
}

/* Section headings */

.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #172b4d;
    margin-top: 25px;
    margin-bottom: 5px;
}

.section-subtitle {
    font-size: 13px;
    color: #718096;
    margin-bottom: 18px;
}

/* Metric cards */

.metric-card {
    background: white;
    border: 1px solid #e5eaf1;
    border-radius: 12px;
    padding: 20px;
    min-height: 100px;
}

.metric-label {
    color: #718096;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #172b4d;
    font-size: 25px;
    font-weight: 800;
    margin-top: 8px;
}

/* Result panels */

.result-box {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 20px;
    min-height: 130px;
    color: #263449;
    line-height: 1.8;
    font-size: 15px;
    overflow-wrap: anywhere;
}

.result-heading {
    color: #172b4d;
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 12px;
}

.corrected-box {
    border-left: 4px solid #25845e;
}

.original-box {
    border-left: 4px solid #8b9bb0;
}

/* Buttons */

.stButton > button {
    background: #2857a4;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 11px 22px;
    font-weight: 600;
    min-height: 44px;
}

.stButton > button:hover {
    background: #1d437f;
    color: white;
    border: none;
}

/* Text area */

.stTextArea textarea {
    background: #ffffff;
    border: 1px solid #dce3ec;
    border-radius: 9px;
    color: #263449;
    font-size: 15px;
    line-height: 1.6;
}

.stTextArea textarea:focus {
    border-color: #3568c0;
    box-shadow: 0 0 0 1px #3568c0;
}

/* Footer */

.app-footer {
    text-align: center;
    color: #8995a5;
    font-size: 12px;
    padding-top: 30px;
    border-top: 1px solid #e5eaf1;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# NAVIGATION
# =====================================================

st.markdown("""
<div class="navbar">
    <div class="brand">✍ Grammar<span>AI</span></div>
    <div class="nav-label">AUTOMATIC GRAMMAR CORRECTION SYSTEM</div>
</div>
""", unsafe_allow_html=True)


# =====================================================
# HERO SECTION
# =====================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">AI-POWERED LANGUAGE ASSISTANT</div>
    <h1>Write better. Communicate clearly.</h1>
    <p>
        Improve your English writing with intelligent grammar correction.
        Enter your text below and let GrammarAI help you create clear,
        grammatically correct sentences while preserving your original meaning.
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# METRICS
# =====================================================

current_text = st.session_state.get("grammar_input", "")

total_corrections = len(st.session_state.history)
word_count = len(current_text.split()) if current_text.strip() else 0
character_count = len(current_text)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">TOTAL CORRECTIONS</div>
        <div class="metric-value">{total_corrections}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">WORD COUNT</div>
        <div class="metric-value">{word_count}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">CHARACTERS</div>
        <div class="metric-value">{character_count}</div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# INPUT SECTION
# =====================================================

st.markdown(
    '<div class="section-title">Grammar Correction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Enter your English text to identify and correct grammatical errors.</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    user_text = st.text_area(
        "Enter your sentence or paragraph",
        height=180,
        placeholder="Example: she go to college everyday and study hard...",
        key="grammar_input"
    )

    button_col1, button_col2 = st.columns([1, 5])

    with button_col1:
        correct_clicked = st.button(
            "Correct Grammar",
            width="stretch"
        )

    with button_col2:
        st.button(
            "Clear Text",
            width="stretch",
            on_click=clear_input
        )


# =====================================================
# GRAMMAR CORRECTION
# =====================================================

if correct_clicked:

    if not user_text.strip():

        st.warning("Please enter a sentence before clicking Correct Grammar.")

    else:

        try:

            with st.spinner("Analyzing your text and correcting grammar..."):

                result = correct_sentence(user_text.strip())

                if isinstance(result, dict):

                    corrected = (
                        result.get("corrected_text")
                        or result.get("corrected_sentence")
                        or result.get("corrected")
                        or result.get("result")
                        or ""
                    )

                else:

                    corrected = str(result)

                if not corrected.strip():
                    raise ValueError(
                        "The correction engine returned an empty result."
                    )

                st.session_state.original_text = user_text.strip()
                st.session_state.corrected_text = corrected.strip()
                st.session_state.error_message = ""

                st.session_state.history.insert(0, {
                    "original": user_text.strip(),
                    "corrected": corrected.strip(),
                    "time": datetime.now().strftime(
                        "%d %b %Y, %I:%M %p"
                    )
                })

                st.session_state.history = (
                    st.session_state.history[:10]
                )

        except Exception as error:

            st.session_state.error_message = str(error)


# =====================================================
# ERROR DISPLAY
# =====================================================

if st.session_state.error_message:

    st.error(
        "Grammar correction failed. Please check whether Ollama is running "
        "and your correction model is available."
    )

    st.caption(st.session_state.error_message)


# =====================================================
# RESULT SECTION
# =====================================================

if st.session_state.corrected_text:

    st.markdown(
        '<div class="section-title">Correction Results</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Review your original text and the AI-corrected version.</div>',
        unsafe_allow_html=True
    )

    original_col, corrected_col = st.columns(2)

    safe_original = (
        st.session_state.original_text
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\n", "<br>")
    )

    safe_corrected = (
        st.session_state.corrected_text
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\n", "<br>")
    )

    with original_col:

        st.markdown(
            '<div class="result-heading">ORIGINAL TEXT</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="result-box original-box">{safe_original}</div>',
            unsafe_allow_html=True
        )

    with corrected_col:

        st.markdown(
            '<div class="result-heading">CORRECTED TEXT</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="result-box corrected-box">{safe_corrected}</div>',
            unsafe_allow_html=True
        )

    # COPY CORRECTED TEXT

    st.markdown("**Copy Corrected Text**")

    st.code(
        st.session_state.corrected_text,
        language=None
    )

    st.success("Grammar correction completed successfully.")


# =====================================================
# RECENT CORRECTIONS
# =====================================================

st.markdown(
    '<div class="section-title">Recent Corrections</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Your recent corrections during this session. This history is not saved permanently.</div>',
    unsafe_allow_html=True
)

if st.session_state.history:

    for index, item in enumerate(st.session_state.history):

        with st.expander(
            f"Correction {index + 1} | {item['time']}"
        ):

            st.markdown("**Original Text**")
            st.write(item["original"])

            st.markdown("**Corrected Text**")
            st.success(item["corrected"])

else:

    st.info("No corrections yet. Your recent results will appear here.")


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="app-footer">
    GrammarAI · Automatic Grammar Correction System
    <br>
    Developed using Python, Streamlit, NLP and AI
</div>
""", unsafe_allow_html=True)
