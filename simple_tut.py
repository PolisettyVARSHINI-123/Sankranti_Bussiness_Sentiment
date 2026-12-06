import os
import json
from datetime import date
from dotenv import load_dotenv

from langchain_tavily import TavilySearch
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. CONFIGURATION

ANALYSIS_DATE = date.today().isoformat()
OUTPUT_FILE = "sankranti_output.json"

STATE_QUERIES = {
    "Andhra Pradesh": (
        "Sankranthi 2027 Andhra Pradesh festival "
        "retail tourism transport business news"
    ),
    "Telangana": (
        "Sankranthi 2027 Telangana festival "
        "retail tourism transport business news"
    ),
    "Tamil Nadu": (
        "Pongal 2027 Tamil Nadu festival "
        "retail agriculture tourism business news"
    ),
    "Kerala": (
        "Makaravilakku 2027 Kerala pilgrimage "
        "tourism hospitality business news"
    ),
    "Karnataka": (
        "Makara Sankranti 2027 Karnataka festival "
        "retail tourism agriculture business news"
    )
}

ALLOWED_LABELS = {
    "Historical",
    "Confirmed_2027",
    "Forecast",
    "Unverified"
}

# 2. API KEYS

def load_api_keys():

    load_dotenv()

    google_api_key = os.getenv("GOOGLE_API_KEY")
    tavily_api_key = os.getenv("TAVILY_API_KEY")

    if not google_api_key:
        raise ValueError("GOOGLE_API_KEY missing in .env")

    if not tavily_api_key:
        raise ValueError("TAVILY_API_KEY missing in .env")

    print("API keys loaded successfully!")

# 3. TAVILY SEARCH

def create_search_tool():

    return TavilySearch(
        max_results=1,
        topic="general",
        search_depth="basic",
        include_answer=False,
        include_raw_content=False
    )

# 4. BUSINESS EVIDENCE

def search_business_data(search_tool):

    all_results = {}

    for state, query in STATE_QUERIES.items():

        try:

            result = search_tool.invoke({"query": query})

            if not isinstance(result, dict):
                raise ValueError("Unexpected Tavily response format")

            results = result.get("results", [])

            all_results[state] = {
                "query": query,
                "results": results
            }

            print(
                f"Search completed: {state} "
                f"({len(results)} results)"
            )

        except Exception as error:

            print(f"Search failed for {state}: {error}")

            all_results[state] = {
                "query": query,
                "results": []
            }

    return all_results

# 5. PREPARE EVIDENCE

def prepare_evidence(search_results):

    evidence = []
    valid_urls = set()

    for state, search_data in search_results.items():

        for item in search_data.get("results", []):

            if not isinstance(item, dict):
                continue

            url = item.get("url")
            title = item.get("title")
            content = item.get("content")

            if not url or not content:
                continue

            if not isinstance(url, str):
                continue

            if not url.startswith(("https://", "http://")):
                continue

            if not isinstance(content, str):
                continue

            valid_urls.add(url)

            evidence.append({
                "state": state,
                "title": title or "Untitled source",
                "url": url,
                "content": content[:500]
            })

    return evidence, valid_urls

# 6. GEMINI MODEL

def create_llm():

    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    print("Using Gemini model:", model_name)

    return ChatGoogleGenerativeAI(
        model=model_name,
        max_retries=2,
        max_output_tokens=2500
    )

# 7.PROMPT

def create_prompt(evidence):

    evidence_json = json.dumps(
        evidence,
        ensure_ascii=False
    )

    return f"""
Analyze Sankranthi/Pongal 2027 business sentiment
for Andhra Pradesh, Telangana, Tamil Nadu, Kerala
and Karnataka.

Date: {ANALYSIS_DATE}

Evidence:
{evidence_json}

Rules:
1. Include all five states exactly once.
2. Maximum one finding per state.
3. Use only claims directly supported by evidence.
4. Never invent facts or statistics.
5. Select evidence_index 0 for the supplied evidence
   of that state.
6. Never generate source URLs.
7. If evidence is insufficient, use empty findings.
8. Historical = previous-year information.
9. Confirmed_2027 = explicitly confirmed 2027 plans.
10. Forecast = evidence-based prediction.
11. Unverified = unclear or insufficient evidence.
12. Never label historical information as Confirmed_2027.
13. Do not force positive sentiment.
14. Score 0-10 only when business evidence supports it.
15. Otherwise use null.
16. Festival dates alone cannot justify a score.
17. Keep findings and reasons short.
18. Do not create sources.

Return valid JSON only.

Use this structure:

{{
  "analysis_date": "{ANALYSIS_DATE}",
  "festival": "Sankranthi and Pongal 2027",
  "states": [
    {{
      "state": "Andhra Pradesh",
      "festival_name": "Sankranthi",
      "findings": [
        {{
          "finding": "Short evidence-based finding",
          "evidence_type": "Historical",
          "evidence_index": 0
        }}
      ],
      "sentiment_score": null,
      "score_reason": "Short reason"
    }}
  ],
  "consolidated_summary": "Short summary",
  "sources": []
}}

Include all five states exactly once.

Use only these evidence labels:
Historical, Confirmed_2027, Forecast, Unverified.

If evidence is insufficient, return empty findings
and a null sentiment score.

Return JSON only. No Markdown or extra text.
"""

# 8. EXTRACT GEMINI RESPONSE

def extract_json_content(response):

    content = response.content

    if isinstance(content, list):

        text_parts = []

        for item in content:

            if isinstance(item, dict):

                if item.get("type") == "text":
                    text_parts.append(item.get("text", ""))

            elif isinstance(item, str):
                text_parts.append(item)

        content = "\n".join(text_parts)

    if not isinstance(content, str):
        raise ValueError("Gemini returned an unsupported response")

    content = content.strip()

    if content.startswith("```"):

        lines = content.splitlines()

        if lines[-1].strip() == "```":
            lines = lines[1:-1]
        else:
            lines = lines[1:]

        content = "\n".join(lines)

        if content.startswith("json"):
            content = content[4:].strip()

    return content

# 9. ASSIGN THE SOURCE URLS

def assign_source_urls(data, evidence):

    for state_data in data.get("states", []):

        state = state_data.get("state")

        state_evidence = [
            item for item in evidence
            if item["state"] == state
        ]

        findings = state_data.get("findings", [])

        for finding in findings:

            if not isinstance(finding, dict):
                raise ValueError("Each finding must be a JSON object")

            index = finding.pop("evidence_index", None)

            if (
                isinstance(index, int)
                and not isinstance(index, bool)
                and 0 <= index < len(state_evidence)
            ):

                finding["source_url"] = (
                    state_evidence[index]["url"]
                )

            else:

                raise ValueError(
                    f"Invalid evidence index for {state}"
                )

    #exact evidence URLs
    used_urls = {
        finding["source_url"]
        for state_data in data.get("states", [])
        for finding in state_data.get("findings", [])
    }

    data["sources"] = [
        {
            "title": item["title"],
            "url": item["url"]
        }
        for item in evidence
        if item["url"] in used_urls
    ]

    return data

# 10. JSON & SOURCES

def validate_output(data, valid_urls):

    expected_states = list(STATE_QUERIES.keys())

    if not isinstance(data, dict):
        raise ValueError("Output must be a JSON object")

    if data.get("analysis_date") != ANALYSIS_DATE:
        raise ValueError("Incorrect analysis_date")

    states = data.get("states")

    if not isinstance(states, list):
        raise ValueError("states must be a list")

    state_names = [
        item.get("state")
        for item in states
        if isinstance(item, dict)
    ]

    if len(state_names) != 5:
        raise ValueError("Exactly five states are required")

    if len(set(state_names)) != 5:
        raise ValueError("Duplicate state names found")

    if set(state_names) != set(expected_states):
        raise ValueError("Missing or incorrect state names")

    for state_data in states:

        findings = state_data.get("findings", [])

        if not isinstance(findings, list):
            raise ValueError("findings must be a list")

        if len(findings) > 1:
            raise ValueError("Maximum one finding per state")

        score = state_data.get("sentiment_score")

        if score is not None:

            if isinstance(score, bool) or not isinstance(
                score, (int, float)
            ):
                raise ValueError(
                    "Sentiment score must be numeric or null"
                )

            if not 0 <= score <= 10:
                raise ValueError(
                    "Sentiment score must be between 0 and 10"
                )

            if not findings:
                raise ValueError(
                    "Score cannot exist without findings"
                )

        for finding in findings:

            if not isinstance(finding, dict):
                raise ValueError(
                    "Each finding must be a JSON object"
                )

            if finding.get("evidence_type") not in ALLOWED_LABELS:
                raise ValueError("Invalid evidence label")

            if (
                finding.get("evidence_type") == "Unverified"
                and score is not None
            ):
                raise ValueError(
                    "Unverified findings cannot have a score"
                )

            url = finding.get("source_url")

            if url not in valid_urls:
                raise ValueError(
                    f"Unsupported finding source URL: {url}"
                )

    sources = data.get("sources", [])

    if not isinstance(sources, list):
        raise ValueError("sources must be a list")

    for source in sources:

        if not isinstance(source, dict):
            raise ValueError(
                "Each source must be a JSON object"
            )

        if source.get("url") not in valid_urls:
            raise ValueError("Unsupported source URL")

    return True

# 11. SAVE JSON OUTPUT

def save_output(data):

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"\nJSON saved successfully: {OUTPUT_FILE}")

# 12.EXECUTION

def main():

    try:

        load_api_keys()

        print("Analysis Date:", ANALYSIS_DATE)

        search_tool = create_search_tool()

        search_results = search_business_data(search_tool)

        evidence, valid_urls = prepare_evidence(search_results)

        if not evidence:
            raise RuntimeError(
                "No valid search evidence found. "
                "Check Tavily API and internet connection."
            )

        print("\nTotal evidence items:", len(evidence))

        llm = create_llm()

        prompt = create_prompt(evidence)

        print("\nGenerating business sentiment analysis...")

        response = llm.invoke(prompt)

        print("\nGemini response received successfully!")

        content = extract_json_content(response)

        data = json.loads(content)

        # URL Tavily evidence
        data = assign_source_urls(data, evidence)

        validate_output(data, valid_urls)

        save_output(data)

        print("\nVALID JSON OUTPUT")

        print(
            json.dumps(
                data,
                indent=4,
                ensure_ascii=False
            )
        )

        usage = getattr(response, "usage_metadata", None)

        if usage:

            print("\nTOKEN USAGE:")
            print("Input tokens:", usage.get("input_tokens"))
            print("Output tokens:", usage.get("output_tokens"))
            print("Total tokens:", usage.get("total_tokens"))

        print("\nPROJECT EXECUTION COMPLETED SUCCESSFULLY!")

    except Exception as error:

        print("\nPROJECT EXECUTION FAILED")
        print("Error:", str(error))


if __name__ == "__main__":
    main()
