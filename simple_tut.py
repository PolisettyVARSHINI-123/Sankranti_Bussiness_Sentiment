import json
import os
from datetime import date
analysis_date = date.today().isoformat()
print("Analysis Date:", analysis_date)
from langchain_tavily import TavilySearch

from getpass import getpass

google_api_key = getpass("Enter valid Gemini API key: ")
os.environ["GOOGLE_API_KEY"] = google_api_key

os.environ["TAVILY_API_KEY"] = getpass("ENTER_TAVILY_API_KEY:")
search_tool = TavilySearch(max_results=5)

queries = [
    "Sankranthi 2027 retail tourism business Andhra Pradesh",
    "Sankranthi 2027 retail travel business Telangana",
    "Pongal 2027 retail agriculture tourism Tamil Nadu",
    "Makaravilakku 2027 pilgrimage tourism business Kerala",
    "Makara Sankranti 2027 retail tourism Karnataka"
]

search_results = []

for query in queries:
    result = search_tool.invoke({"query": query})
    search_results.append(result)

print("\nALL STATE BUSINESS SEARCH RESULTS:")
print(search_results)

def search_business_data(search_tool, queries):

    search_results = []

    for query in queries:
        try:
            result = search_tool.invoke({"query": query})
            search_results.append(result)

            print("Search completed:", query)

        except Exception as e:
            print("Search failed:", query)
            print("Error:", e)

    return search_results



from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
temperature = 0.1
llm= ChatGoogleGenerativeAI(
        model=model,
        
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
        max_output_tokens=1500
    )

prompt = f"""
WEB SEARCH EVIDENCE:
{search_results}

Today's actual analysis date is {analysis_date}.
Act as an expert Business Sentiment Analyst.
Analyze Sankranthi 2027 across AP, TS, TN, KL and KA.

OUTPUT RULES:
1. Include all five South Indian states.
2. Keep each state summary within 2 key findings.
3. Use short phrases instead of long paragraphs.
4. Include cultural, business sentiments.
5. Include one sentiment score per state (0-10),
   only when sufficient evidence exists.
6. Include one consolidated summary.
7. Avoid repeated information.
8. Do not include lengthy explanations.
9. Do not invent business data, statistics, or sources.
10. Return valid JSON only, without Markdown code fences.
11. Use only verified source URLs provided in the input.
12. If evidence is unavailable, use null for sentiment_score.
13. If no verified sources are available, return an empty sources list.
14. Mark unsupported findings as "Unverified".
15. Clearly distinguish historical evidence from future forecasts.
16. Ensure the JSON output is complete and valid.
17. The analysis_date must exactly match the supplied date.
18. If all findings for a state are Unverified,
    sentiment_score must be null.
19. Do not calculate an overall positive or negative
    sentiment without sufficient verified evidence.

"""

try:
    response = llm.invoke(prompt)

    print("Type of response:", type(response).__name__)
    print("Answer:", response.content)
    print("Token usage:", response.usage_metadata)

except Exception as e:
    print("Gemini API Error:", e)

import json
try:
    content = response.content

    if isinstance(content, list):
        content = "".join(
            item["text"] if isinstance(item, dict) and "text" in item
            else str(item)
            for item in content
        )

    data = json.loads(content)

    print("Valid JSON")
    print(data)

except json.JSONDecodeError as e:
    print("Invalid JSON:", e)

except Exception as e:
    print("Error:", e)

print("Response content type:", type(response.content))
print("Response content:", response.content)

