# main.py
import os
from dotenv import load_dotenv
from data_fetcher import get_portfolio_data
from ai_core import get_ai_insights

# --- Configuration ---
# Load API keys from the .env file
load_dotenv()
COVALENT_API_KEY = os.getenv('COVALENT_API_KEY')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# The wallet we want to analyze
TEST_WALLET_ADDRESS = "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045" # vitalik.eth

def run_analysis():
    """Main function to run the portfolio analysis."""
    print("--- Crypto Portfolio Intelligence ---")

    # Check for API keys
    if not COVALENT_API_KEY or not GEMINI_API_KEY:
        print("\nERROR: API keys not found.")
        print("Please make sure you have a .env file with your COVALENT_API_KEY and GEMINI_API_KEY.")
        return

    # --- Step 1: Fetch Data ---
    print(f"\n1. Fetching portfolio data for wallet: {TEST_WALLET_ADDRESS}...")
    portfolio = get_portfolio_data('eth-mainnet', TEST_WALLET_ADDRESS, COVALENT_API_KEY)

    if not portfolio:
        print("   Could not fetch portfolio data. Exiting.")
        return
    
    print(f"   Success! Found {len(portfolio)} assets with value.")

    # --- Step 2: Generate AI Insights ---
    print("\n2. Generating analysis with the Strategic Advisor AI...")
    insights = get_ai_insights(portfolio, GEMINI_API_KEY)
    print("   Success! AI analysis complete.")

    # --- Step 3: Display Results ---
    print("\n--- Strategic Advisor Report ---")
    print(insights)
    print("---------------------------------")


if __name__ == "__main__":
    run_analysis()