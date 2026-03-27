def generate_events(readings):
    events = []
    for r in readings:
        if r.get('TempC', 0) >= 37.5:
            events.append({'timestamp': r['timestamp'], 'severity': 'warning', 'message': 'Elevated temperature detected'})
        if r.get('BPM_avg', 0) >= 95:
            events.append({'timestamp': r['timestamp'], 'severity': 'danger', 'message': 'High heart rate detected'})
    return events
