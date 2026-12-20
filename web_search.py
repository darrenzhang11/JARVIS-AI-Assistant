import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

def search_internet(query):
    client = TavilyClient(
        api_key=os.getenv("TAVILY_API_KEY")
    )

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    results = []

    for result in response["results"]:
        results.append(
            f"Title: {result['title']}\n"
            f"Information: {result['content']}\n"
            f"Source: {result['url']}\n"
        )

    return "\n".join(results)


# Test internet search
if __name__ == "__main__":
    question = input("What would you like to search? ")
    print(search_internet(question))
