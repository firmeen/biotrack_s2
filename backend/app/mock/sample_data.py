from datetime import datetime, timedelta


def _base(now=None):
    return now or datetime.utcnow().replace(microsecond=0)


def mock_readings_for_date(date_text):
    dt = datetime.strptime(date_text, '%Y-%m-%d')
    return [
        {
            'timestamp': (dt + timedelta(minutes=i * 15)).isoformat() + 'Z',
            'IR': 115000 + i * 320,
            'BPM_fast': 90 + (i % 4),
            'BPM_avg': 85 + (i % 3),
            'TempC': round(36.7 + (i % 5) * 0.1, 2),
        }
        for i in range(12)
    ]


def mock_latest_reading():
    now = _base()
    return {
        'timestamp': now.isoformat() + 'Z',
        'IR': 121320,
        'BPM_fast': 92,
        'BPM_avg': 87,
        'TempC': 37.1,
    }
