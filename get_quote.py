import requests
import random

from SecretKeys import API_NINJA_KEY

def get_quote():
    API_KEY = API_NINJA_KEY
    url = "https://api.api-ninjas.com/v1/quotes"

    headers = {
        "X-Api-Key": API_KEY
    }
    params = {
        'category' : 'inspire   ',
        'limit' : 10
    }

    r = requests.get(url, headers=headers)
    r.raise_for_status()
    quotes = r.json()
    q = random.choice(quotes)
    print(f"{q['quote']} — {q.get('author','Unknown')}")

if __name__ == "__main__":
    get_quote()

