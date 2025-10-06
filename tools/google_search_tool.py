# tools/google_search_tool.py
import os
from googleapiclient.discovery import build

def google_search(query: str, top_n: int = 5) -> str:
    """
    Perform a Google Custom Search using the official API.
    Returns summarized text of top results (title, link, snippet).
    """
    service = build(
        "customsearch", "v1",
        developerKey=os.getenv("GOOGLE_API_KEY")
    )

    response = service.cse().list(
        q=query,
        cx=os.getenv("GOOGLE_CSE_ID"),
        num=top_n
    ).execute()

    items = response.get("items", [])
    if not items:
        return "No live results found."

    results_text = []
    for i, item in enumerate(items, start=1):
        title = item.get("title", "No title")
        link = item.get("link", "")
        snippet = item.get("snippet", "")
        results_text.append(f"{i}. {title}\n{snippet}\nURL: {link}\n")

    return "\n".join(results_text)