from datetime import datetime


def utc_iso_now():
    return datetime.utcnow().replace(microsecond=0).isoformat() + 'Z'
