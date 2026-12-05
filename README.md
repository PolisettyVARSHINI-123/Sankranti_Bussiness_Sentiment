 Sankranthi 2027 Business Sentiment Analysis  :

# Project Overview :

Sankranthi 2027 Business Sentiment Analysis is an AI-powered project that analyzes cultural and business sentiment surrounding the Sankranthi/Pongal festival across five South Indian states.

The project uses web search and Generative AI to gather information, identify business trends, and generate structured sentiment analysis in JSON format.

# Objectives :

- Analyze Sankranthi 2027 business sentiment across five South Indian states.
- Identify seasonal business trends and consumer activities.
- Explore retail, tourism, agriculture, hospitality, and transportation sectors.
- Collect web-based information using Tavily Search.
- Generate structured analysis using Google Gemini.
- Produce concise JSON responses with source references.

# Regions Covered :

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

#  Technologies Used :

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | LLM integration |
| Google Gemini | AI-powered analysis |
| Tavily Search | Web information retrieval |
| JSON | Structured output |

#  Project Workflow :

1. Define the analysis date.
2. Search for Sankranthi/Pongal-related business information using Tavily.
3. Collect search results for all five states.
4. Pass the search evidence to Google Gemini.
5. Analyze business and cultural sentiment.
6. Generate structured JSON output.
7. Identify unverified findings and missing evidence.

#  Business Sectors Analyzed :

- Retail and shopping
- Tourism and hospitality
- Agriculture and harvest activities
- Transportation and travel
- Festival-related consumer spending

# Expected Output :

The project generates JSON containing:

- Analysis date
- State-wise key findings
- Sentiment score (0–10), when sufficient evidence exists
- Supporting source URLs
- Consolidated business sentiment summary

**Note:** Sentiment scores are generated only when sufficient supporting evidence is available. Unverified findings are identified separately.

 Installation and Execution :

 1. Clone the repository :

```bash
git clone  https://github.com/PolisettyVARSHINI-123/Sankranti_Bussiness_Sentiment.git
```

 2. Navigate to the project folder :

```bash
cd Sankranti_Bussiness_Sentiment
```

 3. Install dependencies :

```bash
pip install -r requirements.txt
```

 4. Configure API keys :

Set up your Tavily API key and Google Gemini API key as environment variables. Keep API keys private and never upload them to GitHub.

 5. Run the project :

```bash
python simple_tut.py
```

  Key Features :

- Multi-state business sentiment analysis
- AI-powered prompt engineering
- Web search integration
- Evidence-aware sentiment generation
- JSON-based structured responses
- Identification of unsupported findings

 Limitations :

- Search results depend on available web sources.
- Future festival business activity cannot be treated as confirmed market performance.
- Sentiment scores depend on the quality and quantity of available evidence.
- The analysis is not a formal consumer survey or financial market forecast.

 Author :

**Varshini Polisetty**

Aspiring Data Scientist | Generative AI | Python | Prompt Engineering

#  Project Purpose :

Developed as a practical learning project to explore