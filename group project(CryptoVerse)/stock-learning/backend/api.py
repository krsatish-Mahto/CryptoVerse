from flask import Blueprint, jsonify, request, current_app
from models import Course
from app import db
import requests, time

api_bp = Blueprint('api', __name__)

_market_cache = {'ts': 0, 'data': None}
CACHE_TTL = 10

@api_bp.route('/courses')
def get_courses():
    courses = Course.query.order_by(Course.created_at.desc()).all()
    return jsonify([c.to_dict() for c in courses])

@api_bp.route('/course/<int:course_id>')
def get_course(course_id):
    c = Course.query.get_or_404(course_id)
    return jsonify(c.to_dict())

@api_bp.route('/market')
def market():
    now = time.time()
    if now - _market_cache['ts'] < CACHE_TTL and _market_cache['data']:
        return jsonify(_market_cache['data'])

    key = current_app.config.get('FINNHUB_API_KEY')
    if not key:
        return jsonify({'error': 'API key missing'}), 500

    url = f'https://finnhub.io/api/v1/quote?symbol=^NSEI&token={key}'
    try:
        r = requests.get(url, timeout=5)
    except Exception:
        return jsonify({'error': 'fetch failed'}), 502
    if r.status_code != 200:
        return jsonify({'error': 'market fetch failed'}), 502
    data = r.json()
    _market_cache.update({'ts': now, 'data': data})
    return jsonify(data)

@api_bp.route('/search')
def search():
    q = request.args.get('q', '').strip()
    if not q:
        return jsonify([])
    results = Course.query.filter(Course.title.ilike(f'%{q}%')).limit(10).all()
    return jsonify([r.to_dict() for r in results])

@api_bp.route('/contact', methods=['POST'])
def contact():
    payload = request.json or {}
    # TODO: implement email send (SMTP) or third-party here
    return jsonify({'status': 'ok', 'received': payload})
