import requests
import logging
import schedule
import time

# Setup logging
logging.basicConfig(filename='market_check.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# function to fetch Nikkei 225 futures and USD/JPY exchange rates

def fetch_market_data():
    try:
        # Fetching Nikkei 225 futures data
        nikkei_response = requests.get('https://api.example.com/nikkei_futures')  # Replace with an actual API URL
        nikkei_response.raise_for_status()  # Raise an error for bad responses
        nikkei_data = nikkei_response.json()
        nikkei_price = nikkei_data['price']  # Adjust according to the actual response structure

        # Fetching USD/JPY exchange rate
        forex_response = requests.get('https://api.example.com/usd_jpy')  # Replace with an actual API URL
        forex_response.raise_for_status()
        forex_data = forex_response.json()
        usd_jpy_rate = forex_data['rate']  # Adjust according to the actual response structure

        # Log market data
        logging.info(f'Nikkei 225 futures price: {nikkei_price}, USD/JPY rate: {usd_jpy_rate}')
        print(f'Current Nikkei 225 futures price: {nikkei_price}')
        print(f'Current USD/JPY exchange rate: {usd_jpy_rate}')
    except Exception as e:
        logging.error(f'Error fetching market data: {e}')
        print('Could not fetch market data. Check the log for details.')

# Schedule the task to run at 8:15 AM daily
schedule.every().day.at('08:15').do(fetch_market_data)

# Keep the script running
if __name__ == '__main__':
    while True:
        schedule.run_pending()
        time.sleep(60)  # Wait one minute between checks