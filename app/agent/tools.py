from langchain_tavily import TavilySearch


def get_tools():
    return [
        TavilySearch(
            max_results=5,
            topic="general",
            include_raw_content=False,
        )
    ]
