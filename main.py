
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Groq Chat Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        margin-bottom: 1rem;
        border-radius: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Title and description
st.title("🤖 Groq Chat Assistant")
st.markdown("---")
st.write("Ask me anything! Powered by Groq's fast API.")

# Initialize Groq client
@st.cache_resource
def get_groq_client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))

client = get_groq_client()

# Display chat history
st.subheader("Chat History")
chat_container = st.container(height=400)

with chat_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Input section
st.markdown("---")
st.subheader("Your Message")

# User input
user_query = st.text_area(
    "Enter your query here:",
    placeholder="Type your question...",
    height=100,
    label_visibility="collapsed"
)

# Send button
col1, col2 = st.columns([1, 4])

with col1:
    if st.button("📤 Send", use_container_width=True):
        if user_query.strip():
            # Add user message to history
            st.session_state.messages.append({
                "role": "user",
                "content": user_query
            })
            
            # Show loading spinner
            with st.spinner("⏳ Getting response..."):
                try:
                    # Get response from Groq
                    chat_completion = client.chat.completions.create(
                        messages=[
                            {
                                "role": "user",
                                "content": user_query,
                            }
                        ],
                        model="openai/gpt-oss-120b",
                    )
                    
                    # Extract assistant response
                    assistant_response = chat_completion.choices[0].message.content
                    
                    # Add assistant message to history
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": assistant_response
                    })
                    
                    # Rerun to display new messages
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
        else:
            st.warning("⚠️ Please enter a query before sending!")

with col2:
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>Made with ❤️ using Streamlit & Groq</div>",
    unsafe_allow_html=True
)