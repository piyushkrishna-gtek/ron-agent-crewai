"""
RON Agent Streamlit UI - CrewAI Edition
A web interface for the RON Virtual Integrity Consultant.
"""

import streamlit as st
import sys
import os
import base64
import json
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv

# Load environment variables - crewai_ron/.env takes priority
load_dotenv(Path(__file__).parent / '.env', override=True)

from crewai_ron.crew import run_crew

# Page configuration
st.set_page_config(
    page_title="RON - Virtual Integrity Consultant",
    page_icon="🤖",
    layout="wide"
)

# Helper function to decode JWT
def decode_jwt(token):
    try:
        parts = token.split('.')
        if len(parts) >= 2:
            payload = parts[1]
            payload += '=' * (4 - len(payload) % 4)
            decoded = base64.urlsafe_b64decode(payload)
            return json.loads(decoded)
    except:
        return None
    return None

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stTextArea textarea {
        font-size: 1.1rem;
    }
    .response-box {
        background-color: #f0f7ff;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #1E88E5;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🤖 RON - Virtual Integrity Consultant</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">CrewAI Edition | Powered by Claude Haiku 4.5</div>', unsafe_allow_html=True)

# Sidebar with tabs
with st.sidebar:
    tab1, tab2 = st.tabs(["About", "Debug"])

    with tab1:
        st.markdown("### About RON")
        st.markdown("""
        RON helps employees navigate:
        - 🎁 Gift acceptance policies
        - ⚖️ Conflicts of interest
        - 📋 Compliance procedures
        - 🤝 Ethical dilemmas
        - 📜 Company policies
        """)

        st.markdown("---")
        st.markdown("### How to Use")
        st.markdown("""
        1. Type your question below
        2. Press Enter
        3. Wait for the response
        """)

    with tab2:
        st.markdown("### Current Credentials")

        # Get env vars
        api_key = os.getenv("NUCLIA_API_KEY", "NOT SET")
        kb_id = os.getenv("NUCLIA_KB_ID", "NOT SET")
        base_url = os.getenv("NUCLIA_BASE_URL", "NOT SET")
        anthropic_key = os.getenv("ANTHROPIC_API_KEY", "NOT SET")
        model = os.getenv("MODEL", "NOT SET")

        st.markdown("**Nuclia Config:**")
        st.code(f"KB_ID: {kb_id}")
        st.code(f"BASE_URL: {base_url}")
        st.code(f"API_KEY: ...{api_key[-30:] if len(api_key) > 30 else api_key}")

        # Decode JWT to show which KB the key is for
        if api_key != "NOT SET":
            jwt_payload = decode_jwt(api_key)
            if jwt_payload:
                jwt_sub = jwt_payload.get('sub', 'Unknown')
                st.markdown("**JWT Token Info:**")
                st.code(f"sub (Key's KB): {jwt_sub}")

                # Check if they match
                if jwt_sub == kb_id:
                    st.success("✅ API Key matches KB_ID")
                else:
                    st.error("❌ API Key does NOT match KB_ID!")
                    st.warning(f"Key is for: {jwt_sub}")
                    st.warning(f"Config KB: {kb_id}")

        st.markdown("---")
        st.markdown("**Anthropic Config:**")
        st.code(f"MODEL: {model}")
        st.code(f"API_KEY: ...{anthropic_key[-20:] if len(anthropic_key) > 20 else anthropic_key}")

    st.markdown("---")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Initialize session state for chat history
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask RON about company policies, ethics, or compliance..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("RON is thinking..."):
            try:
                response = run_crew(prompt)
                st.markdown(response)

                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #888;'>"
    "RON Agent - CrewAI Edition | For internal use only"
    "</div>",
    unsafe_allow_html=True
)
