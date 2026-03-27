from app.repositories.reading_repository import ReadingRepository
from app.services.event_service import generate_events


class DataService:
    def __init__(self, mode='mock'):
        self.repo = ReadingRepository(mode=mode)

    def get_latest(self):
        latest = self.repo.get_latest()
        latest['overall_status'] = self._status_from_reading(latest)
        return latest

    def get_history(self, date_text):
        return self.repo.get_history_by_date(date_text)

    def get_events(self, date_text):
        readings = self.get_history(date_text)
        return generate_events(readings)

    def get_summary(self, date_text):
        readings = self.get_history(date_text)
        if not readings:
            return {'count': 0, 'avg_bpm': None, 'avg_temp': None}
        count = len(readings)
        avg_bpm = round(sum(r['BPM_avg'] for r in readings) / count, 2)
        avg_temp = round(sum(r['TempC'] for r in readings) / count, 2)
        return {'count': count, 'avg_bpm': avg_bpm, 'avg_temp': avg_temp}

    def get_chart(self, date_text):
        readings = self.get_history(date_text)
        return {
            'labels': [r['timestamp'] for r in readings],
            'series': {
                'IR': [r['IR'] for r in readings],
                'BPM_avg': [r['BPM_avg'] for r in readings],
                'TempC': [r['TempC'] for r in readings],
            },
        }

    @staticmethod
    def _status_from_reading(reading):
        if reading.get('BPM_avg', 0) > 100 or reading.get('TempC', 0) >= 38:
            return 'danger'
        if reading.get('TempC', 0) >= 37.5:
            return 'warning'
        return 'normal'
