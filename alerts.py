
import logging
import os

# Create logs folder
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def check_alerts(system_data):

    alerts = []

    # CPU alert
    if system_data["CPU Usage (%)"] > 80:
        alerts.append("WARNING: High CPU usage!")

    # RAM alert
    if system_data["RAM Usage (%)"] > 85:
        alerts.append("WARNING: High RAM usage!")

    # Disk alert
    if system_data["Disk Usage (%)"] > 90:
        alerts.append("WARNING: Low disk space!")

    # Display and save alerts
    if alerts:

        for alert in alerts:
            print(alert)
            logging.warning(alert)

    else:
        print("System Status: Normal")

    return alerts
