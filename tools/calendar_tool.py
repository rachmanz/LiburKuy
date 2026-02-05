from icalendar import Calendar, Event
from datetime import datetime
import os

def generate_ics(trip_name, start_date_str, end_date_str, user_id):
    cal = Calendar()
    event = Event()
    
    event.add('summary', f"Liburan: {trip_name}")
    event.add('dtstart', datetime.strptime(start_date_str, "%Y-%m-%d"))
    event.add('dtend', datetime.strptime(end_date_str, "%Y-%m-%d"))
    
    cal.add_component(event)
    
    # Simpan di folder sementara
    if not os.path.exists('downloads'): os.makedirs('downloads')
    file_path = f"downloads/trip_{user_id}.ics"
    
    with open(file_path, 'wb') as f:
        f.write(cal.to_ical())
    return file_path