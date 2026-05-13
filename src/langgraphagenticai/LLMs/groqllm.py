import os
import streamlit as st
from langchain_groq import ChatGroq

class GroqLLM:
    def __init__(self, user_control: dict):
        self.user_control = user_control
    
    def get_llm_model(self):
        try:
            groq_api_key = self.user_control.get("GROQ_API_KEY", "")
            selected_groq_model = self.user_control.get("model_selection", "llama3-70b-8192")

            # Check both user_control and environment variable
            if not groq_api_key and not os.environ.get("GROQ_API_KEY", ""):
                st.error("GROQ API Key is missing. Please provide it to proceed.")
                return None
            
            llm = ChatGroq(
                model=selected_groq_model,
                temperature=0,
                groq_api_key=groq_api_key or os.environ.get("GROQ_API_KEY")
            )
        
        except Exception as e:
            raise ValueError(f"Error initializing Groq LLM: {str(e)}")
        
        return llm
