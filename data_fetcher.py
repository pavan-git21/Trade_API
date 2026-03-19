from ddgs import DDGS

def fetch_market_data(sector: str):
    query = f"{sector} sector India market trends news"

    results = []

    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=5):
                results.append(r.get("body", "")) 

    except Exception as e:
        return [f"Error fetching data: {str(e)}"]

    return results