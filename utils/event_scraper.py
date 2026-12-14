import requests
from bs4 import BeautifulSoup
import sqlite3

# ai was used to help debug this page
# HTML parsing and saving scraped events to sqlite
class CampusEventScraper:    
    def __init__(self, base_url):
        self.base_url = base_url
    def scrape_events(self):
        # get request to college events webpage
        headers = {'User-Agent' : 'Mozilla/5.0'}
        response = requests.get(self.base_url, headers=headers)
        # checks if response was successful
        print("Status code:", response.status_code)
        print("Response URL:", response.url)
        print("Response preview:", response.text[:300])
        response.raise_for_status()
        # parses webpage using beautiful soup
        soup = BeautifulSoup(response.text, 'html.parser')
        events = soup.find_all("a", class_="event")
        scraped_events = []
        # loops through the html events and extracts their titles and dates
        for event in events:
            title = event.find("p", class_="title")
            date = event.find("p", class_="date")
            if title and date:
                event_title = title.get_text(strip=True)
                event_date = date.get_text(strip=True)
                location = "Adrian College"
                description = "See Adrian College event calendar for details"

                scraped_events.append(
                    (event_title, event_date, location, description)
                )
        return scraped_events
    def save_events(self, events):
        conn = sqlite3.connect("db/campusconnect.db")
        c = conn.cursor()
# deletes old events before inserting new ones so there are no duplicates
        c.execute("DELETE FROM external_events")
# inserts all events into the table
        c.executemany(
            '''INSERT INTO external_events (title, date, location, description) VALUES (?, ?, ?, ?)''',
            events
        )
        conn.commit()
        conn.close()

        print("Events saved successfully!")
                
# creates scraper, scrapes events, sends events to database
if __name__ =="__main__":
    scraper = CampusEventScraper("https://www.adrian.edu/calendar")
    events = scraper.scrape_events()
    scraper.save_events(events)

    for events in events:
        print(events)
   