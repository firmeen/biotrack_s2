from app.mock.sample_data import mock_latest_reading, mock_readings_for_date


class ReadingRepository:
    def __init__(self, mode='mock'):
        self.mode = mode

    def get_latest(self):
        # MySQL mode can be implemented later with parameterized queries.
        return mock_latest_reading()

    def get_history_by_date(self, date_text):
        return mock_readings_for_date(date_text)
