import streamlit as st      # Import the Streamlit library for building the web app
import os                   # Import os to access environment variables
from dotenv import load_dotenv  # Import dotenv to load variables from the .env file
from google import genai    # Import the Google Gemini AI SDK

# ============================================================
# Load environment variables
# ============================================================

# Load the Gemini API key from the .env file
load_dotenv()

# ============================================================
# Page settings
# ============================================================

# Configure the Streamlit page
st.set_page_config(
    page_title="AI Multiverse",
    layout="wide"
)

# ============================================================
# Sidebar
# ============================================================

# Display the application title in the sidebar
st.sidebar.title("AI Multiverse")

# Display a short description of the application
st.sidebar.header("Description")
st.sidebar.write(
    "AI Multiverse is an AI chatbot that lets you talk with famous personalities."
)

# Display instructions for using the chatbot
st.sidebar.header("Instructions")
st.sidebar.write("""
1. Choose a personality.
2. Type your message.
3. Click **SEND**.
""")

# Display the AI model being used
st.sidebar.header("Model Information")
st.sidebar.write("Gemini 2.0 Flash")

# ============================================================
# AI Settings
# ============================================================

# Allow the user to adjust the AI creativity level
st.sidebar.header("AI Settings")

temperature = st.sidebar.slider(
    "Creativity",
    min_value=0.0,
    max_value=2.0,
    value=1.0,
    step=0.1
)

# Allow the user to choose the maximum response length
max_tokens = st.sidebar.slider(
    "Maximum Response Length",
    min_value=100,
    max_value=2000,
    value=500,
    step=100
)

# Display the application version
st.sidebar.header("Version")
st.sidebar.write("Version 2.0")

# ============================================================
# Main page
# ============================================================

# Display the main title
st.title("AI Multiverse")

# Display a short subtitle
st.caption("Chat with your favorite personalities using Gemini AI")

# Display an informational message
st.info("Responses are AI-generated and may occasionally be inaccurate.")

# ============================================================
# Personality selection
# ============================================================

# Let the user choose which personality to chat with
personality = st.selectbox(
    "Who do you want to talk to?",
    [
        "Keanu Reeves",
        "Dwayne Johnson",
        "Lady Gaga",
        "Bill Gates",
        "Princess Diana",
        "Elon Musk",
        "Morgan Freeman"
    ]
)

# Show the selected personality in the sidebar
st.sidebar.success(f"Current Personality:\n\n{personality}")

# ============================================================
# Gemini API setup
# ============================================================

# Retrieve the API key from the environment variables
api_key = os.getenv("GEMINI_API_KEY")

# Stop the application if the API key is missing
if not api_key:
    st.error("API key is missing.")
    st.stop()

# Create a Gemini client
client = genai.Client(api_key=api_key)

# ============================================================
# User input
# ============================================================

# Create a text box for the user's message
user_message = st.text_input("Say something:")

# Display the number of characters typed
st.caption(f"Characters typed: {len(user_message)}")

# Display some example prompts
st.markdown("### Example prompts")

st.markdown("""
- Give me career advice.
- Tell me a funny story.
- Roast me.
- How can I become successful?
- What's your biggest achievement?
""")

# ============================================================
# Generate AI response
# ============================================================

# Run when the SEND button is clicked
if st.button("SEND"):

    # Check that the user entered a message
    if user_message:

        # Create instructions that tell Gemini how to behave
        ai_instructions = f"""
You are {personality}.

Stay completely in character.

Never say you are an AI.

Speak exactly like {personality} would.

Respond naturally and conversationally.

User:
{user_message}
"""

        try:

            # Show a loading animation while waiting for Gemini
            with st.spinner("Connecting to the multiverse..."):

                # Generate a response using Gemini
                response = client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=ai_instructions,
                    config={
                        "temperature": temperature,
                        "max_output_tokens": max_tokens
                    }
                )

            # Inform the user that the response was generated
            st.success("Message received!")

            # Separate the response from the input section
            st.divider()

            # Display the personality's name
            st.subheader(f"{personality} says:")

            # Display the AI-generated response
            st.markdown(response.text)

            # Display the response length
            st.caption(
                f"Response length: {len(response.text)} characters"
            )

        # Handle any errors that occur while contacting Gemini
        except Exception as e:

            st.error("Unable to connect to Gemini.")

            # Display the error details for debugging
            st.code(str(e))

    # Warn the user if they didn't enter a message
    else:

        st.warning("Please type a message first.")

# ============================================================
# Footer
# ============================================================

# Display a footer at the bottom of the page
st.divider()

st.caption("Built using Streamlit and Google Gemini")