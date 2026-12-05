from dotenv import load_dotenv
import os

def load_api_keys():
    load_dotenv()

    google_api_key = os.getenv("GOOGLE_API_KEY")
    tavily_api_key = os.getenv("TAVILY_API_KEY")

    if not google_api_key or not tavily_api_key:
        raise ValueError("API keys are missing. Check your .env file.")

    print("API keys loaded successfully!")

    return google_api_key, tavily_api_key
model = os.getenv("GEMINI_MODEL")

import json
import os
from datetime import date
analysis_date = date.today().isoformat()
print("Analysis Date:", analysis_date)
from langchain_tavily import TavilySearch


import os
from dotenv import load_dotenv

load_dotenv()

# Read API keys
google_api_key = os.getenv("GOOGLE_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

#  API keys
if not google_api_key or not tavily_api_key:
    raise ValueError("API keys are missing. Check your .env file.")

print("API keys loaded successfully!")

def create_search_tool():
    search_tool = TavilySearch(max_results=1)
    return search_tool
search_tool = create_search_tool()

queries = [
    "Sankranthi 2027 retail tourism business Andhra Pradesh",
    "Sankranthi 2027 retail travel business Telangana",
    "Pongal 2027 retail agriculture tourism Tamil Nadu",
    "Makaravilakku 2027 pilgrimage tourism business Kerala",
    "Makara Sankranti 2027 retail tourism Karnataka"
]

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

search_results = search_business_data(search_tool, queries)

print("\nALL STATE BUSINESS SEARCH RESULTS:")
print(search_results)

from langchain_google_genai import ChatGoogleGenerativeAI

model = "gemini-3.5-flash-lite"

llm = ChatGoogleGenerativeAI(
    model=model,
    max_retries=2,
    max_output_tokens=2500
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
4. Include cultural and business sentiments.
5. Include one sentiment score per state (0-10),
   only when sufficient evidence exists.
6. Include one consolidated summary.
7. Avoid repeated information.
8. Do not include lengthy explanations.
9. Do not invent business data, statistics, or sources.
10. Return valid JSON only, without Markdown code fences.
11. Use only source URLs provided in the input.
12. If evidence is unavailable, use null for sentiment_score.
13. If no reliable sources are available, return an empty sources list.
14. Mark unsupported findings as "Unverified".
15. Clearly distinguish historical evidence from future forecasts.
16. Ensure the JSON output is complete and valid.
17. The analysis_date must exactly match the supplied date.
18. If all findings for a state are Unverified,
    sentiment_score must be null.
19. Do not calculate an overall positive or negative
    sentiment without sufficient evidence.

EVIDENCE AND SCORING RULES:
20. A URL appearing in Tavily results does not automatically
    prove that its content supports a finding.
21. Check the source title, publication date and available content.
22. Use these evidence labels:
    - Historical: evidence from a previous year.
    - Confirmed_2027: explicitly confirmed for 2027.
    - Forecast: a prediction based on available evidence.
    - Unverified: insufficient or unclear evidence.
23. Never label a future prediction as Verified.
24. Do not treat 2026 event details as confirmed 2027 plans.
25. Avoid claims such as "massive", "peak", "highest",
    or "significant growth" unless sources support them.
26. Prefer official government, tourism, transport,
    agriculture and reputable news sources.
27. Treat unsupported blogs and marketing claims cautiously.
28. Define sentiment_score as a qualitative estimate
    of expected business outlook, not actual sales growth.
29. Use this scoring guide:
    0-2 = Strongly negative
    3-4 = Negative
    5-6 = Neutral or mixed
    7-8 = Positive
    9-10 = Strongly positive, only with strong evidence.
30. Return null when evidence is insufficient.
31. Keep a maximum of two concise findings per state.

SENTIMENT SCORE JUSTIFICATION:
1. Evaluate retail, transport, tourism, hospitality,
   agriculture and festival-related businesses.
2. Do not assign a score based only on festival dates.
3. Use historical evidence and credible forecasts
   to support the business outlook.
4. If evidence is weak or insufficient, return null.
5. Do not assign the same score to every state
   unless the evidence independently supports it.
6. A confirmed festival date does not mean
   confirmed business growth.
7. Do not describe an unconfirmed package or event
   as a confirmed 2027 business activity.

SCORE VALIDATION:
1. Before assigning a score, evaluate the quality,
   relevance and date of the supporting evidence.
2. Festival dates alone cannot justify a business score.
3. Historical evidence can support a forecast but
   must not be presented as 2027 actual performance.
4. If sources only describe cultural traditions
   without business evidence, return null.
5. For every non-null score, internally check
   whether the available evidence supports that score.
6. Do not force a positive score for any state.
7. Return null if business evidence is insufficient.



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

    valid_urls = {
        item["url"]
        for search_result in search_results
        for item in search_result.get("results", [])
        if item.get("url")
    }

    invalid_urls = []

    gemini_urls = {
    item["url"]
    for item in data.get("sources", [])
    if isinstance(item, dict) and item.get("url")
}

    states = data.get("states", [])

    if isinstance(states, list):
        for state_details in states:
            for finding in state_details.get("findings", []):
                url = finding.get("source_url")

                if url:
                    gemini_urls.add(url)

    elif isinstance(states, dict):
        for state_name, state_details in states.items():
            for finding in state_details.get("findings", []):
                url = finding.get("source_url")

                if url:
                    gemini_urls.add(url)

    for url in gemini_urls:
        if url not in valid_urls:
            invalid_urls.append(url)

    if invalid_urls:
        print("\nURLs NOT FOUND IN TAVILY RESULTS:")
        for url in invalid_urls:
            print(url)
    else:
        print("\nAll Gemini source URLs match Tavily results.")

    with open("sankranti_output.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("JSON file saved successfully!")
    print("Valid JSON")
    print(data)

except json.JSONDecodeError as e:
    print("Invalid JSON:", e)

except Exception as e:
    print("Error:", e)

print("Response content type:", type(response.content))
