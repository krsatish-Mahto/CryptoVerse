from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os

app = Flask(__name__, instance_relative_config=True)
# load example config if exists, otherwise fallback to defaults
cfg_path = os.path.join(app.instance_path or '', 'config.py')
try:
    os.makedirs(app.instance_path, exist_ok=True)
except Exception:
    pass
if os.path.exists(cfg_path):
    app.config.from_pyfile('config.py')
else:
    app.config.update({
        'SECRET_KEY': 'replace-with-a-strong-secret',
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///../data/app.db',
        'FINNHUB_API_KEY': '',
        'ADMIN_PASSWORD': 'changeme123',
        'RAZORPAY_KEY_ID': '',
        'RAZORPAY_KEY_SECRET': ''
    })

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# import models after db created
from models import Course  # noqa: E402
from api import api_bp      # noqa: E402
from admin import admin_bp  # noqa: E402

app.register_blueprint(api_bp, url_prefix='/api')
app.register_blueprint(admin_bp, url_prefix='/admin')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/courses')
def courses():
    return render_template('courses.html')

@app.route('/course/<int:course_id>')
def course_detail(course_id):
    return render_template('course_detail.html', course_id=course_id)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
