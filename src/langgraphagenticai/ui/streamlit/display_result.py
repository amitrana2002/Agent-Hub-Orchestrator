import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage, BaseMessage

class DisplayResultStreamlit:
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase.lower().strip().replace(" ", "_")
        self.graph = graph
        self.user_message = user_message

    def display_result_on_ui(self):
        if "graph_state" not in st.session_state:
            st.session_state.graph_state = {"messages": []}

        if self.usecase == "basic_chatbot":
            # ✅ FIX: Pass a list of Message Objects, not a raw dict
            input_state = {"messages": [HumanMessage(content=self.user_message)]}
            
            # Update local session state to show the user's message immediately
            st.session_state.graph_state["messages"].append(HumanMessage(content=self.user_message))

            # Stream response
            for event in self.graph.stream(input_state):
                for value in event.values():
                    # The node returns {"messages": [AIMessage(...)]}
                    new_messages = value.get("messages", [])
                    
                    for msg in new_messages:
                        if isinstance(msg, BaseMessage):
                            st.session_state.graph_state["messages"].append(msg)
                        else:
                            # Fallback for raw strings
                            st.session_state.graph_state["messages"].append(AIMessage(content=str(msg)))

        elif self.usecase == "chatbot_with_web":
            # ✅ FIX: Ensure initial state uses Message Objects
            initial_state = {"messages": [HumanMessage(content=self.user_message)]}
            res = self.graph.invoke(initial_state)
            
            # LangGraph returns the full state, we extend our history with it
            if "messages" in res:
                st.session_state.graph_state["messages"] = res["messages"]

        # ✅ Render logic: Consistent and clean
        for msg in st.session_state.graph_state["messages"]:
            if isinstance(msg, HumanMessage):
                with st.chat_message("user"):
                    st.write(msg.content)
            elif isinstance(msg, AIMessage):
                with st.chat_message("assistant"):
                    st.write(msg.content)
            elif isinstance(msg, ToolMessage):
                with st.chat_message("ai"):
                    with st.expander("Tool Call Log"):
                        st.write(msg.content)
            else:
                with st.chat_message("assistant"):
                    st.write(str(msg.content if hasattr(msg, 'content') else msg))