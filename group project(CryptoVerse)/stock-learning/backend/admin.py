from flask import Blueprint, request, current_app, jsonify
from models import Course
from app import db

admin_bp = Blueprint('admin', __name__)

def check_auth(req):
    token = req.headers.get('X-ADMIN-PASS') or req.args.get('pass')
    return token and token == current_app.config.get('ADMIN_PASSWORD')

@admin_bp.route('/create_course', methods=['POST'])
def create_course():
    if not check_auth(request):
        return jsonify({'error': 'unauthorized'}), 401
    data = request.json or {}
    c = Course(
        title=data.get('title','Untitled Course'),
        slug=data.get('slug', data.get('title','').lower().replace(' ','-')),
        description=data.get('description',''),
        level=data.get('level','Beginner'),
        syllabus=data.get('syllabus',''),
        price=data.get('price', 0.0)
    )
    db.session.add(c)
    db.session.commit()
    return jsonify(c.to_dict())
