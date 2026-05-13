import streamlit as st
from src.langgraphagenticai.ui.streamlit.loadui import LoadStreamLitUI
from src.langgraphagenticai.LLMs.groqllm import GroqLLM
from src.langgraphagenticai.graphs.graph_builder import GraphBuilder
from src.langgraphagenticai.ui.streamlit.display_result import DisplayResultStreamlit

def langgraph_agenticai_app():
   """
   Loads and run the Streamlit UI for the LangGraph AgenticAI application.
   This function initializes the UI, handles user input ,configures the LLM Model,
   sets up the graph based on the selected use case, and displays the the output while
   implementing exception handling to ensure a smooth user experience.  
   """

   ##Load UI
   UI = LoadStreamLitUI()
   user_input = UI.load_streamlit_ui()    

   if not user_input:
      st.error("Error: Failed to load user input from the UI ")

   user_message = st.chat_input("Enter your message here:")

   if user_message:
      try:
         ###Configure the LLM Model
         obj_llm_config = GroqLLM(user_control=user_input)
         model = obj_llm_config.get_llm_model()

         if not model:
            st.error("Error: Failed to initialize the LLM model. Please check your configuration.")
            return
         
         #Initialize and set up the graph based on the selected use case
         use_case = user_input.get("usecase_selection", "").lower().replace(" ", "_")

      
         if not use_case:
            st.error("Error: No use case selected. Please select a use case to proceed.")
            return
         
         ##Graph Builder
         graph_builder = GraphBuilder(model)
         try:
              graph = graph_builder.setup_graph(use_case)
              DisplayResultStreamlit(use_case,graph,user_message).display_result_on_ui()
         except Exception as e:
            st.error(f"Error configuring the LLM Model: {str(e)}")
            return
      except Exception as e:
         st.error(f"An unexpected error occurred: {str(e)}")
         return