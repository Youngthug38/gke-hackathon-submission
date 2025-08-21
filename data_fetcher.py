import os
import requests

# This function is the core of our data-gathering logic.
# It takes a wallet address and returns a clean list of their assets.

def get_portfolio_data(chain_name: str, wallet_address: str, api_key: str) -> list[dict]:
    """
    Fetches and processes token balance data for a given wallet address using the Covalent API.

    Args:
        chain_name: The name of the blockchain (e.g., 'eth-mainnet').
        wallet_address: The user's public wallet address.
        api_key: Your Covalent API key.

    Returns:
        A list of dictionaries, each representing a token in the wallet,
        sorted by its USD value. Returns an empty list on failure.
    """
    endpoint = f'/{chain_name}/address/{wallet_address}/balances_v2/'
    url = f"https://api.covalenthq.com/v1{endpoint}"
    
    params = {
        'key': api_key,
        'nft': 'false',  # We decided to exclude NFTs for simplicity
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  # This will raise an error for bad responses
        data = response.json()

        processed_assets = []
        if data and not data.get('error'):
            for item in data.get('data', {}).get('items', []):
                # We only include assets that have a verified USD value
                if item.get('quote') and item.get('quote') > 0.01: # ignore dust
                    asset = {
                        'name': item.get('contract_name'),
                        'ticker': item.get('contract_ticker_symbol'),
                        'balance': float(item.get('balance', 0)) / (10**item.get('contract_decimals', 18)),
                        'value_usd': item.get('quote'),
                        'logo_url': item.get('logo_url')
                    }
                    processed_assets.append(asset)
            
            # Sort by value, so the most important assets are first
            processed_assets.sort(key=lambda x: x['value_usd'], reverse=True)
            return processed_assets
        else:
            print(f"Error from Covalent API: {data.get('error_message')}")
            return []

    except requests.exceptions.RequestException as e:
        print(f"A network or HTTP error occurred: {e}")
        return []