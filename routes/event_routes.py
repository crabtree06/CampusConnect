import os
from flask import Blueprint, render_template
import sqlite3
from utils.event_scraper import CampusEventScraper
event_bp = Blueprint('event', __name__)
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'db', 'campusconnect.db')
DB_PATH = os.path.abspath(DB_PATH)  # Ensures full absolute path
# integration and the database query to display scraped events
@event_bp.route("/events")
def events():
    # creates scraper to get adrian college events and then they are saved to sqlite
    scraper = CampusEventScraper("https://www.adrian.edu/calendar")
    scraped_events = scraper.scrape_events()
    scraper.save_events(scraped_events)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Fetch internal events - Example
    cursor.execute("SELECT title, location, date FROM events")
    internal_events = cursor.fetchall()
    # Print out values for debugging
    print(internal_events)

    # Fetch external events 
    # gets scraped event data from the database and displays it on the webpage
    external_events = []
    cursor.execute("SELECT title, location, date, description FROM external_events")
    external_events = cursor.fetchall()




    

    conn.close()
    return render_template("events.html", internal_events=internal_events, external_events=external_events)