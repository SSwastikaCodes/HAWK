from pymongo import MongoClient
from datetime import datetime
from bson import ObjectId
import config

class Database:
    def __init__(self):
        self.client = MongoClient(config.Config.MONGODB_URI)
        self.db = self.client[config.Config.MONGODB_DB]
        self.threats = self.db.threats
        self.users = self.db.users
        self.alerts = self.db.alerts
    
    def create_indexes(self):
        """Create database indexes for better performance"""
        self.threats.create_index("date")
        self.threats.create_index("status")
        self.threats.create_index("severity")
        self.threats.create_index("source")
        self.users.create_index("email", unique=True)
        self.users.create_index("phone", unique=True)
    
    def insert_threat(self, threat_data):
        """Insert a new threat into the database"""
        threat_data['created_at'] = datetime.utcnow()
        threat_data['updated_at'] = datetime.utcnow()
        result = self.threats.insert_one(threat_data)
        return str(result.inserted_id)
    
    def get_all_threats(self):
        """Get all threats from the database"""
        threats = list(self.threats.find().sort('created_at', -1))
        for threat in threats:
            threat['_id'] = str(threat['_id'])
        return threats
    
    def get_threat_by_id(self, threat_id):
        """Get a specific threat by ID"""
        threat = self.threats.find_one({'_id': ObjectId(threat_id)})
        if threat:
            threat['_id'] = str(threat['_id'])
        return threat
    
    def update_threat_status(self, threat_id, status):
        """Update the status of a threat"""
        result = self.threats.update_one(
            {'_id': ObjectId(threat_id)},
            {'$set': {'status': status, 'updated_at': datetime.utcnow()}}
        )
        return result.modified_count > 0
    
    def get_unprocessed_threats(self):
        """Get threats that haven't been processed by AI yet"""
        threats = list(self.threats.find({'ai_prediction': {'$exists': False}}))
        for threat in threats:
            threat['_id'] = str(threat['_id'])
        return threats
    
    def update_threat_ai_prediction(self, threat_id, ai_prediction, attack_datetime=None):
        """Update threat with AI prediction results"""
        update_data = {
            'ai_prediction': ai_prediction,
            'updated_at': datetime.utcnow()
        }
        if attack_datetime:
            update_data['attack_datetime'] = attack_datetime
        
        result = self.threats.update_one(
            {'_id': ObjectId(threat_id)},
            {'$set': update_data}
        )
        return result.modified_count > 0
    
    def insert_user(self, user_data):
        """Insert a new user into the database"""
        user_data['created_at'] = datetime.utcnow()
        user_data['updated_at'] = datetime.utcnow()
        result = self.users.insert_one(user_data)
        return str(result.inserted_id)
    
    def get_user_by_email(self, email):
        """Get user by email"""
        user = self.users.find_one({'email': email})
        if user:
            user['_id'] = str(user['_id'])
        return user
    
    def get_user_by_id(self, user_id):
        """Get user by ID"""
        user = self.users.find_one({'_id': ObjectId(user_id)})
        if user:
            user['_id'] = str(user['_id'])
        return user
    
    def update_user_otp(self, user_id, otp):
        """Update user's OTP for verification"""
        result = self.users.update_one(
            {'_id': ObjectId(user_id)},
            {'$set': {'otp': otp, 'otp_created_at': datetime.utcnow()}}
        )
        return result.modified_count > 0
    
    def verify_user_otp(self, user_id, otp):
        """Verify user's OTP"""
        user = self.users.find_one({'_id': ObjectId(user_id)})
        if user and user.get('otp') == otp:
            # Mark user as verified
            self.users.update_one(
                {'_id': ObjectId(user_id)},
                {'$set': {'verified': True, 'updated_at': datetime.utcnow()}}
            )
            return True
        return False
    
    def update_user_alert_preferences(self, user_id, sms_enabled, call_enabled):
        """Update user's alert preferences"""
        result = self.users.update_one(
            {'_id': ObjectId(user_id)},
            {'$set': {
                'sms_alerts_enabled': sms_enabled,
                'call_alerts_enabled': call_enabled,
                'updated_at': datetime.utcnow()
            }}
        )
        return result.modified_count > 0
    
    def get_users_with_alerts_enabled(self, alert_type):
        """Get users who have specific alert type enabled"""
        if alert_type == 'sms':
            users = list(self.users.find({'sms_alerts_enabled': True}))
        elif alert_type == 'call':
            users = list(self.users.find({'call_alerts_enabled': True}))
        else:
            users = []
        
        for user in users:
            user['_id'] = str(user['_id'])
        return users

# Global database instance
db = Database()
