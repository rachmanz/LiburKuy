import os
from tavily import TavilyClient

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search_travel_data(query):
    # Agent 1 & 2: Mencari link & info harga dalam satu tarikan API
    search_result = tavily.search(
        query=f"harga tiket pesawat dan hotel {query} traveloka agoda tiket.com",
        search_depth="advanced",
        max_results=5
    )
    return search_result['results']