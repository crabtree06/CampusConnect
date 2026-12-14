import requests
import os
import sqlite3
# saves event data into sqlite
# ai was used to help debug 
class APIClient:
    def __init__(self):
        # stores base url and the api key
        self.base_url = "https://findlocal.community/api/events"
        self.api_key = os.getenv("FINDLOCAL_KEY")
# sends a request to findlocal and returns the event data
    def get_events(self,city):
        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        # parameters for the search on the api key
        params = {
            "city": city,
            "when": "week"
        }

        response = requests.get(
            self.base_url,
            headers=headers,
            params=params
        )

        response.raise_for_status()

        return response.json()["data"]

# saves api event information into the sqlite database
    def save_events(self, events):
        conn = sqlite3.connect("db/campusconnect.db")
        c = conn.cursor()
# clears previous api events to prevent duplicates when new data is aved
        c.execute("DELETE FROM api_data")

        event_rows = []
# loops through api events and organizes the data
        for event in events:
            location = f"{event.get('venue_name') or 'Unknown venue'} - {event.get('venue_address') or 'Address unavailable'}"

            event_rows.append((
                event.get("title"),
                event.get("event_date"),
                location,
                event.get("start_time")
            ))
        c.executemany(
            '''INSERT INTO api_data (title, date, location, time) VALUES (?, ?, ?, ?)''',
            event_rows
        )
        conn.commit()
        conn.close()
        print(f"Successfully saved {len(event_rows)} events!")
# get request for events from the city of charlotte
if __name__ == "__main__":
    api = APIClient()

    events = api.get_events("charlotte")


    print("Number of events:", len(events))
    print("First event title:", events[0]["title"])

    api.save_events(events)