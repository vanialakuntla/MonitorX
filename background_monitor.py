import time
from monitor import get_system_info
from database import create_database, save_data
from alerts import check_alerts

create_database()

print("Background monitoring started...")

while True:
    data = get_system_info()

    save_data(data)
    check_alerts(data)

    print("New system data collected:", data["Timestamp"])

    time.sleep(5)