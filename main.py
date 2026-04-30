import requests
from bs4 import BeautifulSoup

def get_exchange_rates():
    url = "https://bank.gov.ua/ua/markets/exchangerates"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        table = soup.find('table', id='exchangeRates')
        if not table:
            print("Помилка: Не вдалося знайти таблицю на сторінці.")
            return

        header = f"| {'Код цифровий':<13} | {'Код літерний':<13} | {'Назва валюти':<30} | {'Офіційний курс':<15} |"
        separator = "-" * len(header)
        
        print(separator)
        print(header)
        print(separator)

        for row in table.find('tbody').find_all('tr'):
            cols = row.find_all('td')
            if len(cols) >= 5:
                digital_code = cols[0].text.strip()
                letter_code = cols[1].text.strip()
                currency_name = cols[3].text.strip()
                rate = cols[4].text.strip()
                
                print(f"| {digital_code:<13} | {letter_code:<13} | {currency_name:<30} | {rate:<15} |")

        print(separator)

    except Exception as e:
        print(f"Виникла помилка: {e}")

if __name__ == "__main__":
    get_exchange_rates()