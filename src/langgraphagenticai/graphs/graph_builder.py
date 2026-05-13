from langgraph.graph import StateGraph, START, END
from src.langgraphagenticai.state.state import State
from src.langgraphagenticai.nodes.basic_chatbot_node import BasicChatbotNode
from src.langgraphagenticai.tools.search_tool import get_tools, create_tool_nodes
from langgraph.prebuilt import tools_condition
from src.langgraphagenticai.nodes.chatbot_with_web_node import ChatbotWithToolNode

class GraphBuilder:
    def __init__(self, model):
        self.llm = model

    def basic_chatbot_build_graph(self):
        workflow = StateGraph(State)

        chatbot_node = BasicChatbotNode(self.llm)
        workflow.add_node("chatbot", chatbot_node.process)

        workflow.add_edge(START, "chatbot")
        workflow.add_edge("chatbot", END)

        return workflow

    def chatbot_with_web_build_graph(self):
        """
        Builds a chatbot graph with tool integration.
        START -> Chatbot Node -> Tool Node -> END
        """
        workflow = StateGraph(State)

        # Tools
        tools = get_tools()
        tool_node = create_tool_nodes(tools)

        # Chatbot node with tool integration
        chatbot_node = ChatbotWithToolNode(self.llm).create_chatbot(tools)

        # Add nodes
        workflow.add_node("chatbot", chatbot_node)
        workflow.add_node("tools", tool_node)

        # Define edges
        workflow.add_edge(START, "chatbot")
        workflow.add_conditional_edges("chatbot", tools_condition)
        workflow.add_edge("tools", "chatbot")
        workflow.add_edge("chatbot", END)

        return workflow

    def setup_graph(self, use_case: str):
        normalized = use_case.lower().strip().replace(" ", "_")  # <-- strip trailing spaces
        if normalized == "basic_chatbot":
            return self.basic_chatbot_build_graph().compile()
        elif normalized == "chatbot_with_web":
            return self.chatbot_with_web_build_graph().compile()
        else:
            raise ValueError(f"Unknown use case: {use_case}")
