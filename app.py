# app.py
import streamlit as st
import os
from dotenv import load_dotenv

# Import our custom modules
from data_fetcher import get_portfolio_data
from ai_core import get_ai_insights

# --- Page Configuration ---
st.set_page_config(
    page_title="Crypto Portfolio Intelligence",
    page_icon="🧠",
    layout="centered"
)

# --- Load API Keys ---
load_dotenv()
COVALENT_API_KEY = os.getenv('COVALENT_API_KEY')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# --- App Header ---
st.title("🧠 Crypto Portfolio Intelligence")
st.markdown("""
Welcome to the Bank of Anthos's pilot program. This AI-powered agent provides a secure,
read-only analysis of any public crypto wallet. Enter an address below to see the
Strategic Advisor in action.
""")
st.divider()

# --- User Input ---
wallet_address = st.text_input(
    "Enter Ethereum Wallet Address (e.g., vitalik.eth)",
    key="wallet_input"
)

analyze_button = st.button("Analyze Portfolio", type="primary")

# --- Application Logic ---
if analyze_button and wallet_address:
    # Check for API keys first
    if not COVALENT_API_KEY or not GEMINI_API_KEY:
        st.error("API keys not found. Please ensure your .env file is set up correctly.")
    else:
        # Show a loading spinner while fetching data
        with st.spinner("Fetching on-chain data... This may take a moment."):
            portfolio = get_portfolio_data('eth-mainnet', wallet_address, COVALENT_API_KEY)

        # Handle case where no data is found
        if not portfolio:
            st.warning("Could not fetch data for this wallet. Please check the address and try again.")
        else:
            st.success(f"Successfully fetched data for {len(portfolio)} assets!")
            
            # Show a second spinner while the AI is working
            with st.spinner("The Strategic Advisor is analyzing the portfolio..."):
                insights = get_ai_insights(portfolio, GEMINI_API_KEY)

            # --- Display Results ---
            st.divider()
            st.subheader("🤖 Strategic Advisor Report")
            st.markdown(insights) # Use markdown to correctly render bullet points

            st.divider()
            st.subheader("Portfolio Breakdown")
            
            # Show a summary dataframe of all assets
            st.dataframe(
                portfolio,
                column_config={
                    "name": "Asset",
                    "ticker": "Symbol",
                    "balance": st.column_config.NumberColumn("Balance", format="%.4f"),
                    "value_usd": st.column_config.NumberColumn("Value (USD)", format="$%,.2f"),
                    "logo_url": st.column_config.ImageColumn("Logo")
                },
                hide_index=True,
                use_container_width=True
            )
            
            st.divider()
            # This is our "vision" statement for the demo
            st.info("In a full release, you would be able to securely link this wallet to your Anthos Bank profile to unlock a truly unified financial view.", icon="🏦")

# Handle case where button is clicked without an address
elif analyze_button and not wallet_address:
    st.warning("Please enter a wallet address.")