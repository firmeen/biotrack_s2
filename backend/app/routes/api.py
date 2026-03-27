from flask import Blueprint, current_app, jsonify, request

from app.services.data_service import DataService
from app.utils.response import error, success
from app.utils.validators import validate_date_yyyy_mm_dd

api_bp = Blueprint('api', __name__)


def _service():
    return DataService(mode=current_app.config.get('APP_MODE', 'mock'))


@api_bp.get('/health')
def health():
    return jsonify(success({'api': 'biotrack-s2', 'mode': current_app.config.get('APP_MODE', 'mock')}))


@api_bp.get('/latest')
def latest():
    return jsonify(success(_service().get_latest()))


@api_bp.get('/history')
def history():
    date_text = request.args.get('date', '')
    if not validate_date_yyyy_mm_dd(date_text):
        return jsonify(error('Invalid date format. Use YYYY-MM-DD.', {'date': 'invalid'})), 400
    return jsonify(success(_service().get_history(date_text)))


@api_bp.get('/events')
def events():
    date_text = request.args.get('date', '')
    if not validate_date_yyyy_mm_dd(date_text):
        return jsonify(error('Invalid date format. Use YYYY-MM-DD.', {'date': 'invalid'})), 400
    return jsonify(success(_service().get_events(date_text)))


@api_bp.get('/summary')
def summary():
    date_text = request.args.get('date', '')
    if not validate_date_yyyy_mm_dd(date_text):
        return jsonify(error('Invalid date format. Use YYYY-MM-DD.', {'date': 'invalid'})), 400
    return jsonify(success(_service().get_summary(date_text)))


@api_bp.get('/chart')
def chart():
    date_text = request.args.get('date', '')
    if not validate_date_yyyy_mm_dd(date_text):
        return jsonify(error('Invalid date format. Use YYYY-MM-DD.', {'date': 'invalid'})), 400
    return jsonify(success(_service().get_chart(date_text)))
