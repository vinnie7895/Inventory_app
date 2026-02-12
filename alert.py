import time 
from collections import deque

LOG_FILE = "app.log"

# 1️⃣ Place these **at the top-level**, before any functions
# This keeps track of active alerts so we don’t duplicate
delete_alert_active = False
update_alert_active = False

# Sliding window for recent events
recent_events = deque(maxlen=10)  # track last 10 events

# Thresholds
MAX_DELETES = 3  # if more than 3 deletes in window, alert
MAX_UPDATES = 5  # if more than 5 updates in window, alert

def read_log():
    """Read the log file and return lines as a list."""
    with open(LOG_FILE, "r") as f:
        lines = f.readlines()
    return [line.strip() for line in lines]

def parse_event(line):
    """Return type of event from log line."""
    if "Item deleted" in line:
        return "delete"
    elif "Item updated" in line:
        return "update"
    return "other"

def check_alerts():
    global delete_alert_active, update_alert_active

    """Scan recent events and trigger alerts."""
    deletes = sum(1 for e in recent_events if e == "delete")
    updates = sum(1 for e in recent_events if e == "update")

    if deletes >= MAX_DELETES and not delete_alert_active:
        print("⚠️ ALERT: Too many deletes!")
        delete_alert_active = True

    else:
        #reset latch 
        delete_alert_active = False

    if updates >= MAX_UPDATES and not update_alert_active:
        print("⚠️ ALERT: Too many updates!")
        update_alert_active = True

    else:
        update_alert_active = False


def monitor():
    """Continuously watch the log file for new events."""
    seen_lines = 0
    while True:
        lines = read_log()
        new_lines = lines[seen_lines:]
        for line in new_lines:
            event_type = parse_event(line)
            if event_type in ("delete", "update"):
                recent_events.append(event_type)
                print(f"Event: {line}")  # optional: echo event
                check_alerts()
        seen_lines = len(lines)
        time.sleep(1)

if __name__ == "__main__":
    monitor()
