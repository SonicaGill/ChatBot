import os
import groq
import gradio as gr

# Set your Groq API key (Use HF secrets for security)
api_key = os.getenv("GROQ_API_KEY")  # Set this in Hugging Face Spaces secrets

# Initialize Groq client
client = groq.Client(api_key=api_key)

# Function to interact with the Groq API
def chat_with_groq(messages, model="llama-3.3-70b-versatile"):
    """
    Sends a conversation history to Groq API and receives a response.
    :param messages: List of messages for chat history
    :param model: Groq model to use (default: llama-3.3-70b-versatile)
    :return: AI-generated response
    """
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# Function to handle chatbot conversation in Gradio
def chatbot(user_input, history):
    """
    Maintains conversation history and sends queries to Groq API.
    :param user_input: Current user message
    :param history: Previous conversation messages
    :return: AI-generated response
    """
    messages = [{"role": "system", "content": "You are a helpful AI assistant."}]

    for human, bot in history:
        messages.append({"role": "user", "content": human})
        messages.append({"role": "assistant", "content": bot})

    messages.append({"role": "user", "content": user_input})

    # Get AI response
    ai_response = chat_with_groq(messages)

    return ai_response

# Create Gradio chatbot interface
gr.ChatInterface(fn=chatbot, title="Groq AI Chatbot").launch(server_name="0.0.0.0", server_port=7860)
