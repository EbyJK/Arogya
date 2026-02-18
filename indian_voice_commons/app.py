from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime
from pydub import AudioSegment
from indian_voice_commons.utils import remove_silence

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# PostgreSQL Database (Render)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://root:h39aOBekAo9Khpz6eQTTr7772jdOz6QT@dpg-d0s03np5pdvs7392gadg-a.oregon-postgres.render.com/arogya_call'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Upload folder
app.config['UPLOAD_FOLDER'] = 'indian_voice_commons/static/recordings'

db = SQLAlchemy(app)

class Recording(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(120), unique=True, nullable=False)
    language = db.Column(db.String(10), nullable=False)
    phrase = db.Column(db.String(500), nullable=False)
    accent = db.Column(db.String(100), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    approved = db.Column(db.Boolean, default=False)

@app.before_first_request
def create_tables():
    with app.app_context():
        db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    if 'audio' not in request.files:
        flash('No file part')
        return redirect(request.url)

    audio = request.files['audio']
    language = request.form.get('language')
    phrase = request.form.get('phrase')
    accent = request.form.get('accent', '')

    if audio.filename == '':
        flash('No selected file')
        return redirect(request.url)

    if audio and language and phrase:
        # Save file temporarily
        lang_folder = os.path.join(app.config['UPLOAD_FOLDER'], language)
        os.makedirs(lang_folder, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}.wav"
        filepath = os.path.join(lang_folder, filename)
        audio.save(filepath)

        # Remove silence automatically
        processed_audio = remove_silence(filepath)
        processed_audio.export(filepath, format="wav")

        # Save to DB
        new_rec = Recording(filename=filename, language=language,
                            phrase=phrase, accent=accent)
        db.session.add(new_rec)
        db.session.commit()
        flash('Upload successful! Pending admin approval.')
        return redirect(url_for('index'))

    flash('Missing data')
    return redirect(url_for('index'))

@app.route('/admin')
def admin():
    recordings = Recording.query.order_by(Recording.timestamp.desc()).all()
    return render_template('admin.html', recordings=recordings)

@app.route('/approve/<int:rec_id>')
def approve(rec_id):
    rec = Recording.query.get_or_404(rec_id)
    rec.approved = True
    db.session.commit()
    flash('Recording approved')
    return redirect(url_for('admin'))

@app.route('/reject/<int:rec_id>')
def reject(rec_id):
    rec = Recording.query.get_or_404(rec_id)
    lang_folder = os.path.join(app.config['UPLOAD_FOLDER'], rec.language)
    filepath = os.path.join(lang_folder, rec.filename)
    if os.path.exists(filepath):
        os.remove(filepath)
    db.session.delete(rec)
    db.session.commit()
    flash('Recording rejected and deleted')
    return redirect(url_for('admin'))

if __name__ == "__main__":
    app.run(port=5001, debug=True)
