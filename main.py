import httpx
from bs4 import BeautifulSoup


url = 'https://www.masqueradeatlanta.com'
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36"
}

def extract_show_data(show):
    try:
        date = show.find('span', class_='eventStartDate__date').text
        month = show.find('span', class_='eventStartDate__month').text
        venue = show.find('span', class_='js-listVenue').text
        title = show.find('h2', class_='eventHeader__title js-listTitle').text
        support = show.find('h4', class_='eventHeader__support js-listSupport').text

        print(f'{date} {month} {venue} Headliner: {title} Support: {support}')
    except Exception as e:
        pass

def main():
    response = httpx.get(url, headers=headers)
    response_html = response.text
    
    soup = BeautifulSoup(response_html, 'html.parser')
    
    shows = soup.find_all(class_='eventDetails')
    for show in shows:
        extract_show_data(show)


if __name__ == '__main__':
    main()