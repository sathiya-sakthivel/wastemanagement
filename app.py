from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from models import db, Bin
import os

app = Flask(__name__, template_folder='templates')
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///waste_management.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()
    # Add sample bins if none exist
    if not Bin.query.first():
        db.session.add(Bin(location='Park A', capacity=100))
        db.session.add(Bin(location='Street B', capacity=100))
        db.session.add(Bin(location='Mall C', capacity=100))
        db.session.commit()

@app.route('/api/sensor-data', methods=['POST'])
def receive_sensor_data():
    data = request.get_json()
    if not data or 'bin_id' not in data or 'level' not in data:
        return jsonify({'status': 'error', 'message': 'Invalid data'}), 400
    
    bin_id = data['bin_id']
    level = data['level']
    
    bin = Bin.query.get(bin_id)
    if bin:
        bin.current_level = level
        bin.last_updated = db.func.now()
        db.session.commit()
        
        if level >= 100:
            print(f"Alert: Bin {bin_id} at {bin.location} is full!")
            # In a real system, send email or SMS here
        
        return jsonify({'status': 'success'}), 200
    return jsonify({'status': 'error', 'message': 'Bin not found'}), 404

@app.route('/manage')
def manage():
    bins = Bin.query.all()
    return render_template('manage.html', bins=bins)

@app.route('/api/add-bin', methods=['POST'])
def add_bin():
    data = request.get_json()
    if not data or 'location' not in data or 'capacity' not in data:
        return jsonify({'status': 'error', 'message': 'Invalid data'}), 400
    
    new_bin = Bin(location=data['location'], capacity=data['capacity'])
    db.session.add(new_bin)
    db.session.commit()
    return jsonify({'status': 'success', 'id': new_bin.id}), 201

@app.route('/api/delete-bin/<int:bin_id>', methods=['DELETE'])
def delete_bin(bin_id):
    bin = Bin.query.get(bin_id)
    if bin:
        db.session.delete(bin)
        db.session.commit()
        return jsonify({'status': 'success'}), 200
    return jsonify({'status': 'error', 'message': 'Bin not found'}), 404

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)