from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from app.agent.prompts import RESEARCHER_SYSTEM_PROMPT
from app.agent.tools import get_tools


def create_researcher_agent():
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    return create_agent(model, get_tools(), system_prompt=RESEARCHER_SYSTEM_PROMPT)


class ResearcherAgent:
    def __init__(self):
        self.agent = create_researcher_agent()

    def research(self, query: str) -> dict:
        """Run a research query and return the answer."""
        result = self.agent.invoke({"messages": [{"role": "user", "content": query}]})
        answer = result["messages"][-1].content
        return {"answer": answer}

    def stream(self, query: str):
        """Stream research results message by message."""
        for step in self.agent.stream(
            {"messages": [{"role": "user", "content": query}]},
            stream_mode="values",
        ):
            yield step["messages"][-1]

    async def astream_tokens(self, query: str):
        """Stream individual tokens for real-time UI updates."""
        async for event in self.agent.astream_events(
            {"messages": [{"role": "user", "content": query}]},
            version="v2",
        ):
            if event["event"] == "on_chat_model_stream":
                chunk = event["data"].get("chunk")
                if chunk and isinstance(chunk.content, str) and chunk.content:
                    yield chunk.content
