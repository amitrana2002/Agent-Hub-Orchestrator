from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import ToolNode

def get_tools():
    """
    Returns a list of tools to be used in the agentic AI graph.
    """
    # Return a list, not a tuple
    return [TavilySearchResults(max_results=2)]

def create_tool_nodes(tools):
    """
    Creates a single ToolNode that wraps all tools.
    
    Args:
        tools (list): A list of tool instances.
    
    Returns:
        ToolNode: A ToolNode that can execute any of the provided tools.
    """
    # ToolNode can take a list of tools directly
    return ToolNode(tools)
