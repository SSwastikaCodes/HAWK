from flask import Flask, request, jsonify
from flask_cors import CORS
from functools import wraps
import threading
import time
from datetime import datetime

# Import our modules
import config
from models import db
from auth import register_user, verify_otp, login_user, verify_jwt_token, get_user_from_token
from ai_interface import predict_threat, process_new_threats
from alert_system import trigger_alerts
from data_ingestion import start_data_ingestion

app = Flask(__name__)
app.config.from_object(config.Config)

# Enable CORS
CORS(app, origins=config.Config.CORS_ORIGINS)

# Initialize database indexes
db.create_indexes()

def token_required(f):
    """Decorator to require JWT token for protected routes"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Check for token in Authorization header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
            except IndexError:
                return jsonify({'message': 'Token format invalid'}), 401
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            user_id = verify_jwt_token(token)
            if not user_id:
                return jsonify({'message': 'Token is invalid'}), 401
            
            # Get user data and add to request context
            user = db.get_user_by_id(user_id)
            if not user:
                return jsonify({'message': 'User not found'}), 401
            
            request.current_user = user
            
        except Exception as e:
            return jsonify({'message': 'Token is invalid'}), 401
        
        return f(*args, **kwargs)
    
    return decorated

@app.route('/api/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'password', 'phone']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'success': False, 'message': f'{field} is required'}), 400
        
        # Register user
        result = register_user(
            name=data['name'],
            email=data['email'],
            password=data['password'],
            phone=data['phone']
        )
        
        if result['success']:
            return jsonify(result), 201
        else:
            return jsonify(result), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/verify-otp', methods=['POST'])
def verify_otp_endpoint():
    """Verify user's OTP"""
    try:
        data = request.get_json()
        
        if not data.get('user_id') or not data.get('otp'):
            return jsonify({'success': False, 'message': 'user_id and otp are required'}), 400
        
        result = verify_otp(data['user_id'], data['otp'])
        
        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/get-otp/<user_id>', methods=['GET'])
def get_otp_for_testing(user_id):
    """Get OTP for testing purposes (development only)"""
    try:
        user = db.get_user_by_id(user_id)
        if not user:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        if not user.get('otp'):
            return jsonify({'success': False, 'message': 'No OTP found for this user'}), 404
        
        return jsonify({
            'success': True,
            'otp': user['otp'],
            'message': 'OTP retrieved for testing purposes'
        }), 200
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/login', methods=['POST'])
def login():
    """Authenticate user login"""
    try:
        data = request.get_json()
        
        if not data.get('email') or not data.get('password'):
            return jsonify({'success': False, 'message': 'email and password are required'}), 400
        
        result = login_user(data['email'], data['password'])
        
        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 401
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/predict-manual', methods=['POST'])
def predict_manual():
    """Process manual threat prediction from frontend"""
    try:
        data = request.get_json()
        
        if not data.get('message'):
            return jsonify({'success': False, 'message': 'message is required'}), 400
        
        message = data['message']
        
        # Get AI prediction
        prediction, confidence, severity = predict_threat(message)
        
        # Store the manual input as a threat record
        threat_data = {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'time': datetime.now().strftime('%H:%M:%S'),
            'city': None,
            'source': 'Manual Input',
            'message': message,
            'label': 'Manual Check',
            'severity': severity,
            'ai_prediction': {
                'prediction': prediction,
                'confidence': confidence,
                'severity': severity
            },
            'status': 'New'
        }
        
        # Insert into database
        threat_id = db.insert_threat(threat_data)
        
        # Trigger alerts if threat detected
        if 'threat' in prediction.lower():
            trigger_alerts(threat_data)
        
        return jsonify({
            'success': True,
            'prediction': prediction,
            'confidence': confidence,
            'severity': severity,
            'threat_id': threat_id
        }), 200
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/threats', methods=['GET'])
@token_required
def get_threats():
    """Get all threats (protected route)"""
    try:
        threats = db.get_all_threats()
        return jsonify({
            'success': True,
            'threats': threats,
            'count': len(threats)
        }), 200
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/threats/<threat_id>/status', methods=['PUT'])
@token_required
def update_threat_status(threat_id):
    """Update threat status (protected route)"""
    try:
        data = request.get_json()
        
        if not data.get('status'):
            return jsonify({'success': False, 'message': 'status is required'}), 400
        
        success = db.update_threat_status(threat_id, data['status'])
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Threat status updated successfully'
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Threat not found or update failed'
            }), 404
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/alerts/toggle', methods=['PUT'])
@token_required
def toggle_alerts():
    """Update user alert preferences (protected route)"""
    try:
        data = request.get_json()
        user = request.current_user
        
        sms_enabled = data.get('sms_enabled', user.get('sms_alerts_enabled', True))
        call_enabled = data.get('call_enabled', user.get('call_alerts_enabled', True))
        
        success = db.update_user_alert_preferences(
            user['_id'], 
            sms_enabled, 
            call_enabled
        )
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Alert preferences updated successfully',
                'sms_enabled': sms_enabled,
                'call_enabled': call_enabled
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Failed to update alert preferences'
            }), 500
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/user/profile', methods=['GET'])
@token_required
def get_user_profile():
    """Get current user profile (protected route)"""
    try:
        user = request.current_user
        
        return jsonify({
            'success': True,
            'user': {
                'id': user['_id'],
                'name': user['name'],
                'email': user['email'],
                'phone': user['phone'],
                'sms_alerts_enabled': user.get('sms_alerts_enabled', True),
                'call_alerts_enabled': user.get('call_alerts_enabled', True)
            }
        }), 200
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    }), 200

def start_background_processes():
    """Start background processes for data ingestion and AI processing"""
    def ai_processor():
        """Process new threats with AI"""
        while True:
            try:
                process_new_threats()
                time.sleep(60)  # Process every minute
            except Exception as e:
                print(f"Error in AI processing: {e}")
                time.sleep(60)
    
    def data_ingestion_process():
        """Start data ingestion"""
        try:
            start_data_ingestion()
        except Exception as e:
            print(f"Error in data ingestion: {e}")
    
    # Start AI processing thread
    ai_thread = threading.Thread(target=ai_processor, daemon=True)
    ai_thread.start()
    
    # Start data ingestion thread
    ingestion_thread = threading.Thread(target=data_ingestion_process, daemon=True)
    ingestion_thread.start()
    
    print("Background processes started")

if __name__ == '__main__':
    print("Starting Bomb Threat Detection API...")
    print("Initializing background processes...")
    start_background_processes()
    
    print("API Server starting on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
