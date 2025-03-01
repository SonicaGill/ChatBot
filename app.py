import os
import groq
import gradio as gr

# Set your Groq API key (Use Hugging Face Secrets for security)
api_key = os.getenv("GROQ_API_KEY")  # Set this in Hugging Face Spaces secrets

if not api_key:
    raise ValueError("Error: Missing GROQ_API_KEY. Set it in Hugging Face Secrets!")

# Initialize Groq client
client = groq.Client(api_key=api_key)

# Function to interact with Groq API
def chat_with_groq(messages, model="mixtral-8x7b-32768"):
    """
    Sends a conversation history to Groq API and receives a response.
    :param messages: List of messages for chat history
    :param model: Groq model to use (default: mixtral-8x7b-32768)
    :return: AI-generated response
    """
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages
        )
        return response.choices[0].message.content  # ✅ Corrected syntax
    except Exception as e:
        return f"Error: {str(e)}"

# Function to handle chatbot conversation in Gradio
def chatbot(user_input, history=[]):
    """
    Maintains conversation history and sends queries to Groq API.
    :param user_input: Current user message
    :param history: Previous conversation messages
    :return: Updated history with AI response
    """
    if not isinstance(history, list):
        history = []

    messages = [{"role": "system", "content": "You are a helpful AI assistant."}]

    for item in history:
        if isinstance(item, tuple) and len(item) == 2:
            user_text, ai_text = item
            messages.append({"role": "user", "content": user_text})
            messages.append({"role": "assistant", "content": ai_text})

    messages.append({"role": "user", "content": user_input})

    # Get AI response
    ai_response = chat_with_groq(messages)

    # Append to history and return
    history.append((user_input, ai_response))
    return history

# Create Gradio chatbot interface
chatbot_ui = gr.ChatInterface(
    fn=chatbot,
    title="Groq AI Chatbot 🤖",
    description="Chat with an AI assistant powered by Groq!",
)

if __name__ == "__main__":
    chatbot_ui.launch(server_name="0.0.0.0", server_port=7860)
