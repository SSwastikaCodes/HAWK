import hashlib
import secrets
import string
from datetime import datetime, timedelta
import jwt
from models import db
import config
from twilio.rest import Client



def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, hashed_password):
    """Verify password against hash"""
    return hash_password(password) == hashed_password

def generate_otp():
    """Generate a 6-digit OTP"""
    return ''.join(secrets.choice(string.digits) for _ in range(6))

def send_otp_sms(phone_number, otp):
    """Send OTP via SMS using Twilio with improved error handling"""
    
    # Check if Twilio credentials are properly configured
    account_sid = config.Config.TWILIO_ACCOUNT_SID
    auth_token = config.Config.TWILIO_AUTH_TOKEN
    twilio_phone = config.Config.TWILIO_PHONE_NUMBER
    
    # Check if credentials are default/placeholder values
    if (account_sid == 'your-twilio-account-sid' or 
        auth_token == 'your-twilio-auth-token' or 
        twilio_phone == '+1234567890' or
        not account_sid or not auth_token or not twilio_phone):
        
        print(f"⚠️  Twilio not configured - using development mode")
        print(f"📱 OTP for {phone_number}: {otp}")
        print(f"🔑 Your verification code: {otp}")
        print("💡 To enable real SMS, configure Twilio credentials in .env file")
        return True  # Return True so registration continues
    
    try:
        # Initialize Twilio client
        client = Client(account_sid, auth_token)
        
        # Format phone number (ensure it starts with +)
        if not phone_number.startswith('+'):
            phone_number = '+' + phone_number
        
        # Create the message
        message_body = f"Your HaWk verification code is: {otp}. This code will expire in 10 minutes. Do not share this code with anyone."
        
        # Send SMS
        message = client.messages.create(
            body=message_body,
            from_=twilio_phone,
            to=phone_number
        )
        
        print(f"✅ SMS OTP sent to {phone_number}: {otp}")
        print(f"📨 Twilio Message SID: {message.sid}")
        print(f"📱 Status: {message.status}")
        return True
        
    except Exception as e:
        print(f"❌ Failed to send SMS: {str(e)}")
        print(f"🔑 For testing purposes, your OTP is: {otp}")
        print("💡 Check your Twilio credentials and account balance")
        return True  # Return True so registration continues

def register_user(name, email, password, phone):
    """Register a new user"""
    # Check if user already exists
    existing_user = db.get_user_by_email(email)
    if existing_user:
        return {'success': False, 'message': 'User with this email already exists'}
    
    # Hash password
    hashed_password = hash_password(password)
    
    # Generate OTP
    otp = generate_otp()
    
    # Create user data
    user_data = {
        'name': name,
        'email': email,
        'password': hashed_password,
        'phone': phone,
        'verified': False,
        'sms_alerts_enabled': True,
        'call_alerts_enabled': True,
        'otp': otp
    }
    
    # Insert user into database
    user_id = db.insert_user(user_data)
    
    # Send OTP
    if send_otp_sms(phone, otp):
        return {
            'success': True, 
            'message': 'User registered successfully. Please verify your phone number.',
            'user_id': user_id
        }
    else:
        return {'success': False, 'message': 'Failed to send OTP'}

def verify_otp(user_id, otp):
    """Verify user's OTP"""
    if db.verify_user_otp(user_id, otp):
        return {'success': True, 'message': 'Phone number verified successfully'}
    else:
        return {'success': False, 'message': 'Invalid OTP'}

def login_user(email, password):
    """Authenticate user login"""
    user = db.get_user_by_email(email)
    if not user:
        return {'success': False, 'message': 'User not found'}
    
    if not user.get('verified', False):
        return {'success': False, 'message': 'Please verify your phone number first'}
    
    if not verify_password(password, user['password']):
        return {'success': False, 'message': 'Invalid password'}
    
    # Generate JWT token
    token = generate_jwt_token(user['_id'])
    
    return {
        'success': True,
        'message': 'Login successful',
        'token': token,
        'user': {
            'id': user['_id'],
            'name': user['name'],
            'email': user['email'],
            'phone': user['phone']
        }
    }

def generate_jwt_token(user_id):
    """Generate JWT token for user"""
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + config.Config.JWT_ACCESS_TOKEN_EXPIRES,
        'iat': datetime.utcnow()
    }
    return jwt.encode(payload, config.Config.JWT_SECRET_KEY, algorithm='HS256')

def verify_jwt_token(token):
    """Verify JWT token and return user ID"""
    try:
        payload = jwt.decode(token, config.Config.JWT_SECRET_KEY, algorithms=['HS256'])
        return payload['user_id']
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

def get_user_from_token(token):
    """Get user data from JWT token"""
    user_id = verify_jwt_token(token)
    if user_id:
        return db.get_user_by_id(user_id)
    return None
