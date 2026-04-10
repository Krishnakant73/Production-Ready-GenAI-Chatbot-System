import streamlit as st
from services.gemini_service import GeminiService
from services.prompt_manager import (
    career_guidance_prompt,
    resume_analysis_prompt,
    image_resume_prompt
)
from services.memory_manager import (
    init_memory,
    add_message,
    get_history,
    clear_memory
)
from services.resume_parser import extract_text_from_pdf
from services.image_analyzer import read_image
from utils.logger import get_logger
from config.settings import GEMINI_API_KEY


# Logger Setup

logger = get_logger()
logger.info("AI Career Advisor app started")


# Streamlit Page Config

st.set_page_config(
    page_title="AI Career Advisor Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Session State

if "user_api_key" not in st.session_state:
    st.session_state.user_api_key = GEMINI_API_KEY or ""


# Initialize Memory

init_memory()


# FULL FINAL CSS

st.markdown("""
<style>

/* GLOBAL */
html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0b1220, #162033, #22324a);
    color: #ffffff;
}

.block-container {
    max-width: 1000px;
    padding-top: 1.8rem !important;
    padding-bottom: 2rem !important;
}

/* FORCE TEXT COLORS */
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] * {
    color: #f8fafc !important;
}

/* SIDEBAR  */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #08111f 0%, #0d1830 100%);
    border-right: 1px solid rgba(255,255,255,0.06);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 1.6rem;
    padding-bottom: 1rem;
}

.sidebar-title {
    font-size: 1.55rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 0.35rem;
}

.sidebar-sub {
    color: #d1d9e6;
    font-size: 0.96rem;
    line-height: 1.7;
    margin-bottom: 1rem;
}

/* HERO */
.hero {
    text-align: center;
    margin-bottom: 1.3rem;
    padding-top: 0.2rem;
}

.hero h1 {
    font-size: 3rem;
    font-weight: 800;
    color: white;
    margin-bottom: 0.45rem;
}

.hero p {
    color: #e2e8f0;
    font-size: 1.08rem;
    max-width: 760px;
    margin: auto;
    line-height: 1.8;
}

/* FEATURE PILLS */
.pill-wrap {
    text-align: center;
    margin: 1rem 0 1.4rem 0;
}

.pill {
    display: inline-block;
    background: rgba(255,255,255,0.08);
    color: #f1f5f9;
    padding: 0.55rem 0.95rem;
    border-radius: 999px;
    margin: 0.35rem;
    font-size: 0.92rem;
    border: 1px solid rgba(255,255,255,0.06);
}

/* CLEAN CARDS */
.clean-card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 1.15rem 1.15rem;
    margin-top: 0.2rem;
    margin-bottom: 0.7rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 10px 28px rgba(0,0,0,0.16);
}

.clean-card h1,
.clean-card h2,
.clean-card h3,
.clean-card h4,
.clean-card p,
.clean-card label,
.clean-card span,
.clean-card div {
    color: #f8fafc !important;
}

/* BUTTONS */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #06b6d4, #2563eb);
    color: white !important;
    border: none;
    border-radius: 14px;
    padding: 0.75rem 1rem;
    font-size: 1rem;
    font-weight: 600;
    transition: 0.25s ease;
    box-shadow: 0 8px 22px rgba(37, 99, 235, 0.28);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 28px rgba(37, 99, 235, 0.35);
}

.small-btn button {
    padding: 0.5rem 0.8rem !important;
    font-size: 0.9rem !important;
    border-radius: 12px !important;
}

/* INPUTS */
.stTextInput input,
.stTextArea textarea,
.stChatInput textarea {
    border-radius: 14px !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    background: rgba(255,255,255,0.96) !important;
    color: #0f172a !important;
}

/* CHAT INPUT FIX */
[data-testid="stChatInput"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding-top: 0 !important;
    margin-top: 0.6rem !important;
}

/* TABS */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    margin-bottom: 0.5rem;
}

.stTabs [data-baseweb="tab"] {
    background: rgba(255,255,255,0.06);
    border-radius: 12px;
    padding: 10px 18px;
    color: white;
    border: 1px solid rgba(255,255,255,0.06);
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #06b6d4, #2563eb) !important;
    color: white !important;
}

/* REMOVE EMPTY GHOST BOX FROM TABS */
.stTabs [data-baseweb="tab-panel"] {
    padding: 0 !important;
    margin: 0 !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* FILE UPLOADER */
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.03) !important;
    border-radius: 14px !important;
    padding: 0.45rem !important;
    border: 1px dashed rgba(255,255,255,0.08) !important;
}

[data-testid="stFileUploaderDropzone"] {
    padding: 0.7rem !important;
    min-height: auto !important;
    border-radius: 14px !important;
    background: rgba(255,255,255,0.02) !important;
}

/* CHAT MESSAGES */
[data-testid="stChatMessage"] {
    margin-bottom: 0.35rem !important;
    background: transparent !important;
    border: none !important;
}

[data-testid="stChatMessageContent"] {
    font-size: 1rem;
    line-height: 1.75;
    color: #f8fafc !important;
}

/* ALERTS */
[data-testid="stAlert"] {
    border-radius: 14px;
}

/* CAPTION TEXT WHITE */
[data-testid="stCaption"] p,
.stCaption,
.stCaption p,
.st-emotion-cache-16idsys p,
.st-emotion-cache-16idsys,
[data-testid="stMarkdownContainer"] small {
    color: #ffffff !important;
}

/* REMOVE EMPTY BOX ABOVE CAREER CHAT - HIDE FIRST EMPTY DIV IN CLEAN-CARD */
.clean-card > div[data-testid="stVerticalBlock"] > div:empty,
.clean-card > div[data-testid="stVerticalBlock"] > div:first-child:empty,
[data-testid="stTabs"] [data-baseweb="tab-panel"] > div > div:empty,
[data-testid="stTabs"] [data-baseweb="tab-panel"] > div > div:first-child:empty {
    display: none !important;
}

/* TAB PANEL - REMOVE BACKGROUND BOX */
[data-baseweb="tab-panel"] {
    background: transparent !important;
    box-shadow: none !important;
    border: none !important;
    padding: 0 !important;
}

/* HIDE FOOTER / HEADER BG */
footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR

with st.sidebar:
    st.markdown('<div class="sidebar-title"> Gemini API Setup</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sidebar-sub">Paste your Gemini API key to enable chatbot features.</div>',
        unsafe_allow_html=True
    )

    user_key = st.text_input(
        "Gemini API Key",
        value=st.session_state.user_api_key,
        type="password",
        placeholder="Paste your Gemini API key",
        label_visibility="collapsed"
    )

    if st.button(" Save API Key"):
        st.session_state.user_api_key = user_key.strip()
        st.success("API key saved successfully")
        st.rerun()

    if st.session_state.user_api_key:
        st.success("✅ API Connected")
    else:
        st.warning(" API Key Missing")


# Gemini Init

gemini = GeminiService(api_key=st.session_state.user_api_key)


# HERO SECTION

st.markdown("""
<div class="hero">
    <h1> AI Career Advisor Chatbot</h1>
    <p>
        Get smart career guidance, roadmap planning, resume review,
        interview prep, and practical advice powered by Gemini AI.
    </p>
</div>
""", unsafe_allow_html=True)


# FEATURE PILLS

st.markdown("""
<div class="pill-wrap">
    <span class="pill">Career Guidance</span>
    <span class="pill">Resume Review</span>
    <span class="pill">Interview Prep</span>
    <span class="pill">Skill Gap Analysis</span>
    <span class="pill">Roadmap Planning</span>
</div>
""", unsafe_allow_html=True)


# API WARNING

if not st.session_state.user_api_key:
    st.info(" Add your Gemini API key from the sidebar to start using the chatbot.")


# MAIN TABS

tab1, tab2, tab3 = st.tabs([" Career Chat", " Resume PDF", " Resume Image"])


# TAB 1: CAREER CHAT

with tab1:
    col1, col2 = st.columns([6, 1.3])

    with col1:
        st.markdown("""
        <div class="career-chat-header">
            <h3 style="color: white; margin-bottom: 0.3rem;">Career Chat</h3>
            <p style="color: #ffffff; font-size: 0.9rem; opacity: 0.9; margin: 0;">Ask about careers, roadmap, interviews, resume, skills, or switching domains.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="small-btn">', unsafe_allow_html=True)
        if st.button(" Clear Chat"):
            clear_memory()
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # Chat History
    for msg in st.session_state.chat_history:
        role = msg["role"]
        content = msg["parts"][0]

        if role == "model":
            role = "assistant"

        with st.chat_message(role):
            st.markdown(content)

    # Chat Input
    user_input = st.chat_input("Ask about your career, roadmap, resume, interviews, or skills...")

    if user_input:
        add_message("user", user_input)
        logger.info(f"User input received: {user_input}")

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    prompt = career_guidance_prompt(user_input)
                    response = gemini.generate_text_response(
                        prompt=prompt,
                        history=get_history()
                    )

                    st.markdown(response)
                    add_message("model", response)

                except Exception as e:
                    logger.error(f"Error generating response: {str(e)}")
                    st.error(" Something went wrong while generating the response.")


# TAB 2: RESUME PDF

with tab2:
    st.markdown("""
    <div style="margin-bottom: 1rem;">
        <h3 style="color: white; margin-bottom: 0.3rem;">Resume PDF Analysis</h3>
        <p style="color: #ffffff; font-size: 0.9rem; opacity: 0.9; margin: 0;">Upload your resume PDF and get ATS score, missing skills, and resume improvement suggestions.</p>
    </div>
    """, unsafe_allow_html=True)

    pdf_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"],
        key="pdf_resume",
        label_visibility="collapsed"
    )

    if pdf_file:
        try:
            with st.spinner("Reading and analyzing your resume PDF..."):
                resume_text = extract_text_from_pdf(pdf_file)

                if not resume_text.strip():
                    st.warning("No readable text found in this PDF.")
                else:
                    prompt = resume_analysis_prompt(resume_text)
                    response = gemini.generate_text_response(prompt)
                    st.markdown(response)

        except Exception as e:
            logger.error(f"PDF analysis failed: {str(e)}")
            st.error(" Failed to analyze the PDF resume.")


# TAB 3: RESUME IMAGE

with tab3:
    st.markdown("""
    <div style="margin-bottom: 1rem;">
        <h3 style="color: white; margin-bottom: 0.3rem;">Resume Image Analysis</h3>
        <p style="color: #ffffff; font-size: 0.9rem; opacity: 0.9; margin: 0;">Upload a resume screenshot or image and get layout, formatting, and ATS suggestions.</p>
    </div>
    """, unsafe_allow_html=True)

    image_file = st.file_uploader(
        "Upload Resume Image",
        type=["png", "jpg", "jpeg"],
        key="img_resume",
        label_visibility="collapsed"
    )

    if image_file:
        try:
            image_bytes = read_image(image_file)
            prompt = image_resume_prompt()

            with st.spinner("Analyzing resume image..."):
                response = gemini.generate_multimodal_response(
                    prompt=prompt,
                    file_bytes=image_bytes,
                    mime_type=image_file.type
                )

            st.markdown(response)

        except Exception as e:
            logger.error(f"Image analysis failed: {str(e)}")
            st.error(" Failed to analyze the uploaded resume image.")