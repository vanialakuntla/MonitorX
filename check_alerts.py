
from alerts import check_alerts

# Sample system information
test_data = {
    "CPU Usage (%)": 95,
    "RAM Usage (%)": 90,
    "Disk Usage (%)": 95
}

# Check alerts
check_alerts(test_data)
