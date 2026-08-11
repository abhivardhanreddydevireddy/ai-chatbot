import streamlit as st
from google import genai
from dotenv import load_dotenv
load_dotenv()
# --- Configuration ---
import os
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

# --- Page Setup ---
st.set_page_config(page_title="JARVIS", page_icon="🤖", layout="centered")

# --- Custom CSS ---
st.markdown("""
<style>
    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* App background */
    .stApp {
        background-color: #0f1117;
    }

    /* Header */
    .chat-header {
        text-align: center;
        padding: 20px 0 10px 0;
        border-bottom: 1px solid #2a2a3d;
        margin-bottom: 20px;
    }
    .chat-header h1 {
        color: #ffffff;
        font-size: 1.8rem;
        font-weight: 700;
        margin: 0;
    }
    .chat-header p {
        color: #888;
        font-size: 0.85rem;
        margin: 4px 0 0 0;
    }

    /* Chat container */
    .chat-container {
        display: flex;
        flex-direction: column;
        gap: 16px;
        padding: 10px 0;
        margin-bottom: 20px;
    }

    /* User message - RIGHT side */
    .user-row {
        display: flex;
        justify-content: flex-end;
        align-items: flex-end;
        gap: 10px;
    }
    .user-bubble {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white;
        padding: 12px 18px;
        border-radius: 20px 20px 4px 20px;
        max-width: 70%;
        font-size: 0.95rem;
        line-height: 1.5;
        box-shadow: 0 2px 12px rgba(99, 102, 241, 0.3);
        word-wrap: break-word;
    }
    .user-avatar {
        width: 36px;
        height: 36px;
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1rem;
        flex-shrink: 0;
    }

    /* Bot message - LEFT side */
    .bot-row {
        display: flex;
        justify-content: flex-start;
        align-items: flex-end;
        gap: 10px;
    }
    .bot-bubble {
        background: #1e1e2e;
        color: #e2e8f0;
        padding: 12px 18px;
        border-radius: 20px 20px 20px 4px;
        max-width: 70%;
        font-size: 0.95rem;
        line-height: 1.5;
        border: 1px solid #2a2a3d;
        box-shadow: 0 2px 8px rgba(0,0,0,0.3);
        word-wrap: break-word;
    }
    .bot-avatar {
        width: 36px;
        height: 36px;
        background: linear-gradient(135deg, #06b6d4, #3b82f6);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1rem;
        flex-shrink: 0;
    }

    /* Timestamp */
    .timestamp {
        font-size: 0.7rem;
        color: #555;
        margin-top: 2px;
        padding: 0 8px;
    }
    .user-timestamp { text-align: right; }
    .bot-timestamp { text-align: left; }

    /* Input area */
    .stChatInput {
        border-top: 1px solid #2a2a3d;
        padding-top: 10px;
    }
    .stChatInput textarea {
        background-color: #1e1e2e !important;
        color: #e2e8f0 !important;
        border: 1px solid #2a2a3d !important;
        border-radius: 12px !important;
    }

    /* Thinking indicator */
    .thinking {
        display: flex;
        align-items: center;
        gap: 8px;
        color: #888;
        font-size: 0.85rem;
        padding: 8px 0;
    }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("""
<div class="chat-header">
    <h1>🤖 JARVIS </h1>
    <p>Powered by Google Gemini • Ask me anything</p>
</div>
""", unsafe_allow_html=True)

# --- Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = []

# --- Display Messages ---
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f"""
        <div class="chat-container">
            <div class="user-row">
                <div class="user-bubble">{message["content"]}</div>
                <div class="user-avatar">👤</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-container">
            <div class="bot-row">
                <div class="bot-avatar">🤖</div>
                <div class="bot-bubble">{message["content"]}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# --- Input ---
if prompt := st.chat_input("Type your message..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Show user message immediately
    st.markdown(f"""
    <div class="chat-container">
        <div class="user-row">
            <div class="user-bubble">{prompt}</div>
            <div class="user-avatar">👤</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Build history
    history = "\n".join(
        [f"{m['role'].capitalize()}: {m['content']}" for m in st.session_state.messages]
    )

    # Get response
    with st.spinner(""):
        st.markdown('<div class="thinking">🤖 Thinking...</div>', unsafe_allow_html=True)
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=history
        )
        reply = response.text

    # Add and show bot message
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.markdown(f"""
    <div class="chat-container">
        <div class="bot-row">
            <div class="bot-avatar">🤖</div>
            <div class="bot-bubble">{reply}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- Welcome message if no chat ---
if not st.session_state.messages:
    st.markdown("""
    <div style="text-align:center; padding: 60px 20px; color: #555;">
        <div style="font-size: 3rem;">👋</div>
        <p style="font-size: 1rem; margin-top: 10px;">Start a conversation! Ask me anything.</p>
    </div>
    """, unsafe_allow_html=True)