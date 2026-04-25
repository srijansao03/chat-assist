import streamlit as st
import requests

# Set page configuration
st.set_page_config(page_title="Chat Assist", layout="centered")

# Title
st.title("💬 Chat Assist")
st.markdown("---")

# Backend URL
BACKEND_URL = "http://127.0.0.1:8000"


@st.cache_data(ttl=30)
def fetch_models():
    """Fetch locally installed models from the backend."""
    try:
        resp = requests.get(f"{BACKEND_URL}/models", timeout=10)
        if resp.status_code == 200:
            return resp.json().get("models", [])
    except Exception:
        pass
    return []


# Auto-detect models
available_models = fetch_models()

# Sidebar for model selection
st.sidebar.header("⚙️ Settings")

if available_models:
    selected_model = st.sidebar.selectbox(
        "Choose a Model:",
        available_models,
        index=0,
    )
else:
    st.sidebar.warning("⚠️ No models found. Make sure Ollama is running and has models installed.")
    selected_model = None

if available_models:
    st.sidebar.markdown(f"**Current Model:** `{selected_model}`")

# Refresh button to re-scan models
if st.sidebar.button("🔄 Refresh Models"):
    st.cache_data.clear()
    st.rerun()

st.sidebar.markdown("---")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_model" not in st.session_state:
    st.session_state.current_model = selected_model

# Update model if changed
if selected_model != st.session_state.current_model:
    st.session_state.current_model = selected_model
    st.session_state.messages = []  # Clear chat history when model changes
    st.info(f"✅ Switched to {selected_model}")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input section
user_input = st.chat_input("Type your message here...")

if user_input:
    if not selected_model:
        st.error("❌ No model selected. Please install a model via `ollama pull <model>`.")
    else:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_input})

        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input)

        # Show loading spinner and get response from backend
        with st.spinner(f"Generating response using {st.session_state.current_model}..."):
            try:
                # Send request to backend with selected model
                payload = {"prompt": user_input, "model": st.session_state.current_model}
                response = requests.post(f"{BACKEND_URL}/generate", json=payload, timeout=120)

                if response.status_code == 200:
                    data = response.json()
                    bot_response = data.get("response", "No response received")

                    # Add bot message to chat history
                    st.session_state.messages.append({"role": "assistant", "content": bot_response})

                    # Display bot message
                    with st.chat_message("assistant"):
                        st.markdown(bot_response)
                else:
                    error_message = f"Error: {response.status_code} - {response.text}"
                    st.error(error_message)
            except requests.exceptions.ConnectionError:
                st.error("❌ Could not connect to backend. Make sure the FastAPI server is running on http://127.0.0.1:8000")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
model_display = st.session_state.current_model or "None"
st.markdown(f"**Current Model:** {model_display} | **Powered by:** FastAPI + Ollama")
