from src.langgraphagenticai.state.state import State
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.graph.message import add_messages
from typing import Dict


class ChatbotWithToolNode:
    def __init__(self, model):
        self.llm = model

    def process(self, state: State) -> Dict:
        """
        Processes the input state and returns updated state with messages.
        """
        user_input = state["messages"][-1].content if state["messages"] else ""
        llm_response = self.llm.invoke([HumanMessage(content=user_input)])

        # Wrap tool response as AIMessage
        tools_response = AIMessage(content=f"Tool integration for: {user_input}")

        # Always return updated state using add_messages
        return add_messages(state, [llm_response, tools_response])

    def create_chatbot(self, tools):
        """
        Returns a node function bound with tools.
        """
        if isinstance(tools, tuple):
            tools = list(tools)

        llm_with_tools = self.llm.bind_tools(tools)

        def chatbot_node(state: State) -> Dict:
            response = llm_with_tools.invoke(state["messages"])
            # Ensure response is a BaseMessage
            if isinstance(response, str):
                response = AIMessage(content=response)
            return add_messages(state, [response])

        return chatbot_node
