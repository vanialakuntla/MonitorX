from database import create_database, save_data
from alerts import check_alerts
import psutil
import platform
import os
from datetime import datetime, timedelta


def get_system_info():

    # 1. CPU information
    cpu_usage = psutil.cpu_percent(interval=1)

    # 2. RAM information
    memory = psutil.virtual_memory()

    # 3. Disk information
    disk_path = os.path.abspath(os.sep)
    disk = psutil.disk_usage(disk_path)

    # 4. Network information
    network = psutil.net_io_counters()

    # 5. System uptime
    boot_time = psutil.boot_time()
    uptime_seconds = datetime.now().timestamp() - boot_time

    uptime = str(timedelta(seconds=int(uptime_seconds)))

    # 6. Collect system information
    system_data = {

        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "Operating System": platform.system(),

        "CPU Usage (%)": cpu_usage,

        "RAM Usage (%)": memory.percent,

        "Total RAM (GB)": round(memory.total / (1024 ** 3), 2),

        "Available RAM (GB)": round(memory.available / (1024 ** 3), 2),

        "Disk Usage (%)": disk.percent,

        "Total Disk (GB)": round(disk.total / (1024 ** 3), 2),

        "Free Disk (GB)": round(disk.free / (1024 ** 3), 2),

        "Network Sent (MB)": round(network.bytes_sent / (1024 ** 2), 2),

        "Network Received (MB)": round(network.bytes_recv / (1024 ** 2), 2),

        "System Uptime": uptime
    }

    return system_data


# Test the monitoring engine
if __name__ == "__main__":
    data = get_system_info()
    create_database()
    save_data(data)

    print("\n========== SYSTEM MONITOR ==========\n")

    for key, value in data.items():

        print(f"{key}: {value}")

    print("\n==========ALERT SYSTEM==============")

    alerts = check_alerts(data)
    if not alerts:
        print("SYSTEM STATUS NORMAL")
    else:
        print("SYSTEM STATUS WARNING")    

    print("\n==================================")
