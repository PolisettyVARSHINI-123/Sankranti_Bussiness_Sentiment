 # Sankranthi 2027 Business Sentiment Analysis

An AI-powered project that analyzes cultural and business sentiment surrounding the Sankranthi/Pongal 2027 festival across five South Indian states using web search, LangChain, and Google Gemini.

# Project Overview :

Sankranthi and Pongal are major harvest festivals celebrated across South India. These festivals create seasonal business opportunities in retail, tourism, agriculture, hospitality, and transportation.

This project uses Tavily Search to collect web-based information and Google Gemini through LangChain to analyze festival-related business trends and generate structured sentiment analysis in JSON format.

# Objectives :

- Analyze Sankranthi/Pongal 2027 business sentiment across five South Indian states.
- Identify seasonal business trends and consumer activities.
- Explore retail, tourism, agriculture, hospitality, and transportation sectors.
- Collect web-based information using Tavily Search.
- Generate evidence-based analysis using Google Gemini.
- Produce concise JSON responses with source references.
- Identify insufficient or unverified information.

# Regions Covered :

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

# Technologies Used :

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | LLM integration and workflow |
| Google Gemini | AI-powered sentiment analysis |
| Tavily Search | Web information retrieval |
| JSON | Structured output |
| python-dotenv | Environment variable management |

# Project Workflow :

1. Define the analysis date.
2. Search for Sankranthi/Pongal-related business information using Tavily.
3. Collect search evidence for all five states.
4. Prepare and validate the collected evidence.
5. Pass the evidence to Google Gemini through LangChain.
6. Analyze cultural and business sentiment.
7. Generate structured JSON output.
8. Validate state coverage, evidence labels, sentiment scores, and source URLs.
9. Save the final results to a JSON file.

# Business Sectors Analyzed :

- Retail and shopping
- Tourism and hospitality
- Agriculture and harvest activities
- Transportation and travel
- Festival-related consumer activities

# Key Features :

- Multi-state business sentiment analysis.
- Automated web search integration.
- AI-powered prompt engineering.
- Evidence-aware sentiment generation.
- Historical, Confirmed_2027, Forecast, and Unverified evidence classification.
- Sentiment scoring from 0 to 10 when sufficient evidence is available.
- Exact source URL validation using original search evidence.
- Structured JSON output generation.
- Environment-based API key management.
- Error handling for search and output validation.

# Evidence Classification :

| Evidence Type | Description |
|---|---|
| Historical | Information from previous years |
| Confirmed_2027 | Explicitly confirmed information for 2027 |
| Forecast | Evidence-based future prediction |
| Unverified | Unclear or insufficient supporting evidence |

# Sentiment Score Interpretation :

| Score | Business Outlook |
|---|---|
| 0–2 | Strongly Negative |
| 3–4 | Negative |
| 5–6 | Neutral or Mixed |
| 7–8 | Positive |
| 9–10 | Strongly Positive |

**Note:** Sentiment scores represent qualitative business outlook, not actual sales growth. Scores are generated only when sufficient supporting evidence is available. Otherwise, the score is returned as null.

# Expected Output :

The project generates `sankranti_output.json`, containing:

- Analysis date
- Festival information
- State-wise findings
- Evidence classification
- Sentiment score and justification
- Supporting source URLs
- Consolidated business sentiment summary

# Installation and Execution :

 1. Clone the Repository:

```bash
git clone https://github.com/PolisettyVARSHINI-123/Sankranti_Bussiness_Sentiment.git
```

 2. Navigate to the Project Folder:

```bash
cd Sankranti_Bussiness_Sentiment
```

 3. Install Dependencies:

```bash
pip install -r requirements.txt
```

 4. Configure API Keys:

Create a `.env` file in the project folder:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Keep API keys private. Never upload your actual `.env` file to GitHub.

 5. Run the Project:

```bash
python simple_tut.py
```

After successful execution, the generated JSON output is saved as:

```text
sankranti_output.json
```

 Latest Execution Results:

**Execution Date:** December 6, 2026

**Execution Status:** Successfully Completed

# Token Usage :

| Metric | Tokens |
|---|---:|
| Input Tokens | 1,812 |
| Output Tokens | 794 |
| Total Tokens | 2,606 |

The project uses a compact evidence-based prompt and limited search results to reduce token consumption while maintaining the required state-wise analysis.

# Limitations :

- Search results depend on the availability and relevance of web sources.
- Limited search results may not represent the complete business situation.
- Future festival activities cannot automatically be treated as confirmed events.
- Sentiment scores depend on the quality and quantity of available evidence.
- Source URL validation confirms that URLs come from collected search evidence; it does not independently verify the truth of every claim.
- The analysis is not a formal consumer survey or financial market forecast.

# Future Improvements :

- Integrate additional reliable and official information sources.
- Improve evidence relevance and source quality.
- Compare historical festival trends with future business expectations.
- Expand the analysis to more regions and business sectors.
- Add visual dashboards for sentiment comparison.

# Author :

**Varshini Polisetty**

Aspiring Data Scientist | Generative AI | Python | Prompt Engineering

# Project Purpose :

Developed as a practical learning project to explore Generative AI, prompt engineering, LangChain integration, web search automation, and evidence-based business sentiment analysis.

This project demonstrates how AI can combine web-based evidence with structured outputs to analyze festival-related business trends across multiple regions.