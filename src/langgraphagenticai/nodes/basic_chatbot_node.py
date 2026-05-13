from src.langgraphagenticai.state.state import State
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from langgraph.graph.message import add_messages
from typing import Dict
import streamlit as st

class BasicChatbotNode:
    def __init__(self, model):
        self.llm = model

    def process(self, state: State) -> Dict:
        """
        Processes conversation history and returns the updated state.
        """
        # Debugging: See what is coming into the node
        print("Node Input State:", state)

        # Passing the entire list of messages allows the LLM to see the conversation history
        # If state["messages"] is empty, we handle that gracefully
        messages = state.get("messages", [])
        
        if not messages:
            return {"messages": [AIMessage(content="I didn't receive any input.")]}

        # Invoke LLM with the list of messages
        llm_response = self.llm.invoke(messages)

        # Ensure the response is a Message object (mostly handles edge cases)
        if isinstance(llm_response, str):
            llm_response = AIMessage(content=llm_response)

        # Return the new message in a dict; LangGraph's 'add_messages' 
        # in your State definition will handle the appending.
        return {"messages": [llm_response]}