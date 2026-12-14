from flask import Blueprint, render_template
import sqlite3
from utils.api import APIClient

api_bp = Blueprint('api', __name__)

@api_bp.route("/api")
# retrieves events and displays database results
def api():
        api_client = APIClient()
        api_events = api_client.get_events("charlotte")
        api_client.save_events(api_events)
        conn = sqlite3.connect("db/campusconnect.db")
        conn.row_factory = sqlite3.Row
        c = conn.cursor()

        c.execute("SELECT * FROM api_data")
        api_data = c.fetchall()

        conn.close()

        return render_template("api.html", events=api_data)
    
