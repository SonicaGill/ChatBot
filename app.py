# app.py
import os
import sys
import subprocess
from datetime import datetime
import gradio as gr
import groq

# Ensure required packages are installed
def install_missing_packages():
    required_packages = ['groq', 'gradio']
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

install_missing_packages()

# Load API Key securely
GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # Fetch from environment

if not GROQ_API_KEY:
    raise ValueError("Groq API key is missing. Please set it as an environment variable.")

# Initialize Groq client
client = groq.Client(api_key=GROQ_API_KEY)

def chat_with_groq(messages, model="mixtral-8x7b-32768"):
    """
    Sends a conversation history to Groq API and receives a response.
    """
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

def chatbot(user_input, history=[]):
    """
    Handles conversation by maintaining history and sending queries to Groq API.
    """
    messages = [{"role": "system", "content": "You are a helpful AI assistant named Sonica's Bot."}]
    
    for human, bot in history:
        messages.append({"role": "user", "content": human})
        messages.append({"role": "assistant", "content": bot})
    
    messages.append({"role": "user", "content": user_input})
    
    ai_response = chat_with_groq(messages)
    history.append((user_input, ai_response))
    return ai_response, history

# Create Gradio chatbot interface
gr.Interface(
    fn=chatbot,
    inputs=[gr.Textbox(label="User Input"), gr.State()],
    outputs=[gr.Textbox(label="Sonica's Bot Response"), gr.State()],
    title="Groq AI Chatbot",
    description="Chat with Sonica's Bot powered by Groq AI.",
    live=True
).launch()