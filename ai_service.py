import httpx
from config import OPENROUTER_API_KEY

def analyze_with_ai(sector: str, market_data: list):
    try:
        
        data_text = "\n".join(market_data)

        prompt = f"""
        You are a financial analyst.

        Analyze the {sector} sector in India using the data below.

        Data:
        {data_text}

        Give output in this format:
        - Market Trends
        - Opportunities
        - Risks
        - Conclusion
        """

        response = httpx.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "meta-llama/llama-3-8b-instruct",
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            },
            timeout=30.0
        )

        result = response.json()

      
        if "choices" in result:
            return result["choices"][0]["message"]["content"]
        else:
            return f"AI Error: {result}"

    except Exception as e:
        return f"AI Error: {str(e)}"