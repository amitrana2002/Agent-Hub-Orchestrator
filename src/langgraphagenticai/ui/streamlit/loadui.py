import streamlit as st
import os

from src.langgraphagenticai.ui.uiconfig import Config

class LoadStreamLitUI:
    def __init__(self):
        self.config = Config()
        self.user_control = {}

    def load_streamlit_ui(self):
        st.set_page_config(page_title="HELLO WORLD" + self.config.get_page_title(),layout="wide")
        st.header(self.config.get_page_title())


        with st.sidebar:
            # Get options from config
            llm_options = self.config.get_llm_options()
            usecase_options = self.config.get_usecase_options()

            #LLM Options
            self.user_control['llm_selection'] = st.selectbox("Select LLM", llm_options)

            if self.user_control['llm_selection'] == "Groq":
                #Model selection
                model_options = self.config.groq_model_options()
                self.user_control['model_selection'] = st.selectbox("Select Groq Model", model_options) 
                self.user_control["GROQ_API_KEY"] = st.session_state["GROQ_API_KEY"] = st.text_input("API KEY", type="password")

                #Validate API Key
                if not self.user_control["GROQ_API_KEY"]:
                    st.warning("Please enter your GROQ API Key to proceed.")

            ##Use Case Options
            self.user_control['usecase_selection'] = st.selectbox("Select Use Case", usecase_options)

            if self.user_control['usecase_selection'] == "Chatbot with Web":
                os.environ["TAVILY_API_KEY"]=self.user_control['TAVILY_API_KEY'] = st.session_state["TAVILY_API_KEY"] = st.text_input("TAVILY API KEY", type="password")

                #Validate API Key
                if not self.user_control["TAVILY_API_KEY"]:
                    st.warning("Please enter your TAVILY API Key to proceed.")

        return self.user_control
    