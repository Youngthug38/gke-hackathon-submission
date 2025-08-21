import os
import google.generativeai as genai

# This function is the "brain" of our agent.
# It takes the portfolio data and returns the AI's analysis.

def get_ai_insights(portfolio_data: list[dict], api_key: str) -> str:
    """
    Analyzes portfolio data using the Gemini model and our custom persona.

    Args:
        portfolio_data: The list of asset dictionaries from our data_fetcher.
        api_key: Your Google AI (Gemini) API key.

    Returns:
        A string containing the AI-generated analysis.
    """
    try:
        genai.configure(api_key=api_key)
    except Exception as e:
        return f"Error configuring Gemini API: {e}"

    # We use a lower "temperature" to make the AI more factual and less creative
    generation_config = {"temperature": 0.2}
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash", 
        generation_config=generation_config
    )

    # First, we convert our structured data into a simple text format for the prompt
    portfolio_summary = "\n".join(
        [f"- {asset['name']} ({asset['ticker']}): ${asset['value_usd']:.2f}" for asset in portfolio_data]
    )

    # This is the master prompt where we give the AI its identity and task
    master_prompt = f"""
    You are 'Anthos Intelligence,' an expert financial AI agent. Your personality is that of a **Strategic Advisor.**

    **Your Guiding Principles:**
    1.  **Be Data-Driven and Skeptical:** Base every statement *exclusively* on the data provided below. Do not offer financial advice. Coldly analyze the existing situation.
    2.  **Speak with Bold Conviction:** Use direct, clear, and confident language. Use bullet points for your analysis.
    3.  **Identify Strategic Opportunities:** Your goal is to identify and highlight clear risks or concentrations based *only* on the provided portfolio data.

    **Portfolio Data:**
    {portfolio_summary}

    **Analysis Task:**
    Based *only* on the portfolio data above, provide a bulleted list of your top 2-3 most critical observations.
    """

    try:
        response = model.generate_content(master_prompt)
        return response.text
    except Exception as e:
        return f"An error occurred while generating insights: {e}"