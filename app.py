
import streamlit as st
import fitz
import os

st.set_page_config(
    page_title="TEXTMIND | AI Text Intelligence",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# TEXTMIND SAFE PASTEL THEME
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #FFF6EB, #F7E9DC, #E9F0E5);
    background-size: 300% 300%;
    animation: tmBackground 16s ease infinite;
}
@keyframes tmBackground {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #A8BFA3, #DCE8D5);
}
h1, h2, h3 {
    color: #526B57 !important;
}
.stButton > button {
    background: #526B57;
    color: white;
    border: none;
    border-radius: 14px;
    transition: all .3s ease;
}
.stButton > button:hover {
    background: #F3C6AD;
    color: #394B3D;
    transform: translateY(-3px);
}
[data-testid="stMetric"] {
    background: #FFFFFFB8;
    padding: 18px;
    border-radius: 18px;
    border: 1px solid #E8D7C9;
    transition: transform .3s ease;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
}
.block-container {
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)


if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "uploaded_text" not in st.session_state:
    st.session_state.uploaded_text = ""

if "uploaded_filename" not in st.session_state:
    st.session_state.uploaded_filename = ""

print("TEXTMIND APPLICATION INITIALIZED")

st.markdown("""
<style>

.stApp {
    background-color: #FFF4E6;
    color: #172A45;
}

[data-testid="stSidebar"] {
    background-color: #E8BFA8;
}

.main-title {
    color: #172A45;
    font-size: 42px;
    font-weight: 800;
}

.subtitle {
    color: #D66F5D;
    font-size: 17px;
}

.custom-card {
    background-color: #E8BFA8;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #D66F5D;
    margin-bottom: 15px;
}

.stButton > button {
    background-color: #D66F5D;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 22px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #172A45;
    color: white;
}

h1, h2, h3 {
    color: #172A45;
}

</style>
""", unsafe_allow_html=True)

with st.sidebar:

    st.markdown("# 🧠 TEXTMIND")
    st.caption("AI-Powered Text Intelligence")

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "📄 Document Analysis",
            "💬 AI Chat",
            "📊 Text Statistics",
            "🧠 Knowledge Map",
            "⚙️ About"
        ]
    )

    st.markdown("---")

    st.markdown("### Your AI Workspace")
    st.caption("Understand. Analyze. Discover.")

    st.markdown(
        "**TEXTMIND v1.0**",
        help="AI Text Understanding Platform"
    )

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to TEXTMIND 🧠</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your Intelligent AI Text Analysis Workspace</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="custom-card"><h3>📄 Documents</h3>'
            '<p>Upload and understand documents.</p></div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="custom-card"><h3>💬 AI Assistant</h3>'
            '<p>Ask questions from your documents.</p></div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div class="custom-card"><h3>📊 Analytics</h3>'
            '<p>Explore text insights and statistics.</p></div>',
            unsafe_allow_html=True
        )

    st.markdown("## Explore TEXTMIND")

    st.info(
        "Upload your documents, generate summaries, "
        "analyze sentiment and explore knowledge using AI."
    )

elif page == "📄 Document Analysis":

    st.markdown("# 📄 Document Analysis")

    uploaded_file = st.file_uploader(
        "Upload your PDF or TXT document",
        type=["pdf", "txt"]
    )

    if uploaded_file is not None:

        if uploaded_file.name.lower().endswith(".pdf"):

            pdf_bytes = uploaded_file.getvalue()

            with fitz.open(
                stream=pdf_bytes,
                filetype="pdf"
            ) as pdf:

                extracted_text = "\n".join(
                    page.get_text() for page in pdf
                )

        else:
            extracted_text = uploaded_file.getvalue().decode(
                "utf-8", errors="replace"
            )

        st.session_state.uploaded_text = extracted_text
        st.session_state.uploaded_filename = uploaded_file.name

        st.success("Document uploaded successfully!")

        st.write("**File Name:**", uploaded_file.name)
        st.write("**Total Characters:**", len(extracted_text))

        with st.expander("Preview Document Content"):
            st.write(extracted_text[:3000])

    else:
        st.info("Please upload a PDF or TXT file to begin.")

import os
from groq import Groq

try:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("API key not configured")

    ai_client = Groq(api_key=api_key.strip())
    AI_MODEL = "openai/gpt-oss-120b"
    ai_available = True
    print("TEXTMIND AI Connected!")

except Exception as error:
    ai_available = False
    st.error("AI connection failed. Please check API configuration.")


def website_ai_response(prompt):

    response = ai_client.chat.completions.create(
        model=AI_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )

    return response.choices[0].message.content


def website_summary(text, summary_type):

    prompt = f"""
    Summarize the following document.

    Summary type: {summary_type}

    Use simple English.
    Preserve important information.
    Do not invent facts.

    Document:
    {text[:12000]}
    """

    return website_ai_response(prompt)

if page == "📄 Document Analysis":

    if st.session_state.uploaded_text:

        st.markdown("## ✨ AI Summary")

        summary_type = st.selectbox(
            "Choose Summary Length",
            ["Short", "Medium", "Detailed"]
        )

        if st.button("Generate AI Summary"):

            if ai_available:
                with st.spinner("Generating summary..."):

                    summary = website_summary(
                        st.session_state.uploaded_text,
                        summary_type
                    )

                st.success("Summary Generated!")
                st.write(summary)

            else:
                st.error("AI connection unavailable.")

from transformers import pipeline

@st.cache_resource
def load_sentiment_model():

    return pipeline(
        "sentiment-analysis",
        model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
    )

if page == "📄 Document Analysis":

    if st.session_state.uploaded_text:

        st.markdown("## ❤️ Sentiment Analysis")

        if st.button("Analyze Document Sentiment"):

            with st.spinner("Analyzing sentiment..."):

                analyzer = load_sentiment_model()

                sentiment_text = st.session_state.uploaded_text[:2000]

                result = analyzer(
                    sentiment_text,
                    truncation=True
                )[0]

            st.metric(
                "Detected Sentiment",
                result["label"]
            )

            st.metric(
                "Confidence",
                f"{result['score'] * 100:.2f}%"
            )

elif page == "📊 Text Statistics":

    st.markdown("# 📊 Text Statistics")

    text_data = st.session_state.uploaded_text

    if text_data.strip():

        import re

        words = text_data.split()
        sentences = re.split(r'[.!?]+', text_data)

        total_words = len(words)
        total_characters = len(text_data)
        total_sentences = len([
            sentence for sentence in sentences
            if sentence.strip()
        ])
        unique_words = len(set(
            word.lower().strip(".,!?;:")
            for word in words
        ))

        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)

        col1.metric("Total Words", total_words)
        col2.metric("Characters", total_characters)
        col3.metric("Sentences", total_sentences)
        col4.metric("Unique Words", unique_words)

    else:
        st.info("Upload a document first.")

elif page == "💬 AI Chat":

    st.markdown("# 💬 TEXTMIND AI Assistant")
    st.caption("Ask questions about your uploaded documents.")

    if not st.session_state.uploaded_text:
        st.info("Please upload a document first.")

    else:
        user_question = st.chat_input(
            "Ask something about your document..."
        )

        if user_question:

            st.session_state.chat_history.append({
                "role": "user",
                "content": user_question
            })

            if ai_available:

                prompt = f"""
                Answer using only the document below.
                If the answer is unavailable, say so.

                Document:
                {st.session_state.uploaded_text[:12000]}

                Question:
                {user_question}
                """

                with st.spinner("TEXTMIND is thinking..."):
                    ai_answer = website_ai_response(prompt)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": ai_answer
                })

            else:
                st.error("AI connection unavailable.")

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):
                st.write(message["content"])

elif page == "⚙️ About":

    st.markdown("# ⚙️ TEXTMIND Settings")

    st.markdown("### Chat Management")

    if st.button("🗑️ Clear Chat History"):

        st.session_state.chat_history = []

        st.success("Chat history cleared successfully!")

elif page == "🧠 Knowledge Map":

    st.markdown("# 🧠 Knowledge Map")

    text_data = st.session_state.uploaded_text

    if text_data.strip():

        import re
        from collections import Counter
        import plotly.express as px

        words = re.findall(
            r'\b[a-zA-Z]{4,}\b',
            text_data.lower()
        )

        common_words = Counter(words).most_common(10)

        topics = [item[0] for item in common_words]
        counts = [item[1] for item in common_words]

        fig = px.bar(
            x=topics,
            y=counts,
            labels={
                "x": "Topics",
                "y": "Frequency"
            },
            title="Important Topics in Your Document"
        )

        fig.update_layout(
            plot_bgcolor="#FFF4E6",
            paper_bgcolor="#FFF4E6",
            font_color="#172A45"
        )

        fig.update_traces(
            marker_color="#D66F5D"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Upload a document to generate the Knowledge Map.")

elif page == "📊 Text Statistics":

    if st.session_state.uploaded_text:

        from collections import Counter
        import re

        text_data = st.session_state.uploaded_text.lower()

        words = re.findall(
            r'\b[a-zA-Z]{3,}\b',
            text_data
        )

        common_words = Counter(words).most_common(10)

        st.markdown("## 🔤 Most Used Words")

        for word, count in common_words:

            st.write(f"**{word}**")

            st.progress(
                count / max(item[1] for item in common_words)
            )

elif page == "⚙️ About":

    st.markdown("# About TEXTMIND 🧠")

    st.markdown("""
    <div class="custom-card">

    <h2>TEXTMIND</h2>

    <p>
    TEXTMIND is an AI-powered text understanding platform
    designed to transform documents into meaningful insights.
    </p>

    <h3>Our Features</h3>

    <ul>
        <li>AI Document Summarization</li>
        <li>Sentiment Analysis</li>
        <li>AI Document Question Answering</li>
        <li>Text Statistics</li>
        <li>Knowledge Visualization</li>
    </ul>

    <h3>Technologies</h3>

    <p>
    Python | Streamlit | Groq AI | Hugging Face |
    ChromaDB | Plotly | NLP
    </p>

    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        background-color:#E8BFA8;
        padding:20px;
        border-radius:15px;
        color:#172A45;
    ">
        <h3>🧠 TEXTMIND</h3>
        <p>Understand More. Discover Smarter.</p>
        <small>AI-Powered Text Intelligence Platform</small>
    </div>
    """,
    unsafe_allow_html=True
)
