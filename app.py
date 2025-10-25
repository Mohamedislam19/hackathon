"""
Hospital Resource Optimization System - Flask Application
Main application file
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from backend.database import db, get_patients, get_resources, get_beds, get_operating_rooms
from backend.optimization import ResourceOptimizer, calculate_utilization_metrics
import json
from datetime import datetime
import pandas as pd

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
CORS(app)  # Enable CORS for all routes

# Initialize database (SQLite - connects on demand)
db.connect()

# Initialize optimizer
optimizer = ResourceOptimizer()


@app.route('/')
def index():
    """Main dashboard"""
    return render_template('index.html')


@app.route('/optimize')
def optimize_page():
    """Optimization page"""
    return render_template('optimize.html')


@app.route('/analytics')
def analytics_page():
    """Analytics page"""
    return render_template('analytics.html')


# API Routes

@app.route('/api/resources', methods=['GET'])
def api_resources():
    """Get all resources"""
    try:
        resources = get_resources()
        metrics = calculate_utilization_metrics(resources)
        return jsonify({
            'success': True,
            'resources': resources,
            'metrics': metrics
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/patients', methods=['GET'])
def api_patients():
    """Get all patients"""
    try:
        patients = get_patients()
        return jsonify({
            'success': True,
            'patients': patients,
            'count': len(patients)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/optimize/beds', methods=['POST'])
def api_optimize_beds():
    """Optimize bed allocation"""
    try:
        data = request.json
        
        # Get patients and beds
        patients = data.get('patients', [])
        beds = data.get('beds', [])
        
        if not patients or not beds:
            return jsonify({
                'success': False,
                'error': 'Patients and beds data required'
            }), 400
        
        # Run optimization
        result = optimizer.optimize_bed_allocation(patients, beds)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/optimize/or', methods=['POST'])
def api_optimize_or():
    """Optimize operating room scheduling"""
    try:
        data = request.json
        
        surgeries = data.get('surgeries', [])
        operating_rooms = data.get('operating_rooms', [])
        
        if not surgeries or not operating_rooms:
            return jsonify({
                'success': False,
                'error': 'Surgeries and operating rooms data required'
            }), 400
        
        # Run optimization
        result = optimizer.optimize_operating_rooms(surgeries, operating_rooms)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/beds', methods=['GET'])
def api_beds():
    """Get all beds"""
    try:
        beds = get_beds()
        return jsonify({
            'success': True,
            'beds': beds,
            'count': len(beds)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/operating-rooms', methods=['GET'])
def api_operating_rooms():
    """Get all operating rooms"""
    try:
        operating_rooms = get_operating_rooms()
        return jsonify({
            'success': True,
            'operating_rooms': operating_rooms,
            'count': len(operating_rooms)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/analytics', methods=['GET'])
def api_analytics():
    """Get analytics data"""
    try:
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        from backend.database import get_analytics_data
        data = get_analytics_data(start_date, end_date)
        
        # Calculate statistics
        if data:
            df_data = pd.DataFrame(data)
            stats = {
                'total_patients': len(data),
                'by_department': df_data['department'].value_counts().to_dict(),
                'by_status': df_data['status'].value_counts().to_dict(),
                'avg_priority': round(df_data['avg_priority'].mean(), 2) if 'avg_priority' in df_data else 0
            }
        else:
            stats = {}
        
        return jsonify({
            'success': True,
            'data': data,
            'statistics': stats
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/add-patient', methods=['POST'])
def api_add_patient():
    """Add a new patient"""
    try:
        data = request.json
        
        from backend.database import add_patient
        result = add_patient(
            name=data.get('name'),
            age=data.get('age'),
            priority=data.get('priority', 1),
            department=data.get('department'),
            medical_condition=data.get('medical_condition'),
            estimated_stay_days=data.get('estimated_stay_days', 3)
        )
        
        return jsonify({
            'success': result is not None,
            'message': 'Patient added successfully'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def api_stats():
    """Get overall statistics"""
    try:
        patients = get_patients()
        resources = get_resources()
        
        stats = {
            'total_patients': len(patients),
            'total_resources': len(resources),
            'total_capacity': sum(r.get('total_capacity', 0) for r in resources),
            'allocated': sum(r.get('allocated', 0) for r in resources),
            'available_beds': sum(1 for r in resources if r.get('resource_type') == 'bed' and r.get('status') == 'available'),
            'pending_patients': sum(1 for p in patients if p.get('status') == 'pending')
        }
        
        return jsonify({
            'success': True,
            'stats': stats
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


if __name__ == '__main__':
    port = int(os.getenv('SERVER_PORT', 5000))
    host = os.getenv('SERVER_HOST', '127.0.0.1')
    app.run(host=host, port=port, debug=True)

