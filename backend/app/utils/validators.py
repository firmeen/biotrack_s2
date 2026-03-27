from datetime import datetime


def validate_date_yyyy_mm_dd(value):
    if not value:
        return False
    try:
        datetime.strptime(value, '%Y-%m-%d')
    except ValueError:
        return False
    return True
