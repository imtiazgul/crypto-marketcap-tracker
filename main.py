import requests

def fetch_top_cryptos():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 10,
        "page": 1,
        "sparkline": "false"
    }
    response = requests.get(url, params=params)
    return response.json()

def display_top_cryptos(data):
    print(f"{'Rank':<5} {'Name':<15} {'Price':<12} {'Market Cap':<15} {'24h Change':<10}")
    for i, crypto in enumerate(data, 1):
        name = crypto['name']
        price = f"${crypto['current_price']:.2f}"
        market_cap = f"${crypto['market_cap'] / 1e9:.2f}B"
        change = f"{crypto['price_change_percentage_24h']:.2f}%"
        print(f"{i:<5} {name:<15} {price:<12} {market_cap:<15} {change:<10}")

if __name__ == "__main__":
    data = fetch_top_cryptos()
    display_top_cryptos(data)
