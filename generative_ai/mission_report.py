from datetime import datetime

def generate_report(event):

    report = f"""
    Mission Report
    Time: {datetime.now()}

    Event: {event}

    Drone Status: Operational
    Action Taken: Rescue team alerted
    """

    return report