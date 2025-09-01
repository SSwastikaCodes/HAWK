#!/usr/bin/env python3
"""
Data Storage Check Script for HaWk
This script shows you where your data is stored and what's in the database.
"""

import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_database_storage():
    """Check where data is stored and show current data"""
    print("🗄️  HaWk Data Storage Information")
    print("=" * 50)
    
    # Get MongoDB connection details
    mongodb_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/bomb_threat_db')
    db_name = 'bomb_threat_db'
    
    print(f"📍 Database Location: {mongodb_uri}")
    print(f"📊 Database Name: {db_name}")
    print()
    
    try:
        # Connect to MongoDB
        client = MongoClient(mongodb_uri, serverSelectionTimeoutMS=5000)
        db = client[db_name]
        
        print("✅ Connected to MongoDB successfully!")
        print()
        
        # Check collections
        collections = db.list_collection_names()
        print(f"📁 Collections in database: {collections}")
        print()
        
        # Check threats collection
        if 'threats' in collections:
            threats_count = db.threats.count_documents({})
            print(f"🚨 Threats Collection: {threats_count} documents")
            
            if threats_count > 0:
                print("📋 Recent threats:")
                recent_threats = list(db.threats.find().sort('created_at', -1).limit(3))
                for i, threat in enumerate(recent_threats, 1):
                    print(f"  {i}. {threat.get('message', 'No message')[:50]}...")
                    print(f"     Status: {threat.get('status', 'Unknown')}")
                    print(f"     Date: {threat.get('created_at', 'Unknown')}")
                    print()
        else:
            print("🚨 Threats Collection: Empty")
        
        # Check users collection
        if 'users' in collections:
            users_count = db.users.count_documents({})
            print(f"👥 Users Collection: {users_count} documents")
            
            if users_count > 0:
                print("📋 Registered users:")
                users = list(db.users.find({}, {'name': 1, 'email': 1, 'verified': 1, 'created_at': 1}))
                for i, user in enumerate(users, 1):
                    print(f"  {i}. {user.get('name', 'Unknown')} ({user.get('email', 'No email')})")
                    print(f"     Verified: {user.get('verified', False)}")
                    print(f"     Created: {user.get('created_at', 'Unknown')}")
                    print()
        else:
            print("👥 Users Collection: Empty")
        
        # Check alerts collection
        if 'alerts' in collections:
            alerts_count = db.alerts.count_documents({})
            print(f"🔔 Alerts Collection: {alerts_count} documents")
        else:
            print("🔔 Alerts Collection: Empty")
        
        print()
        print("📊 Database Summary:")
        print(f"  - Total Collections: {len(collections)}")
        print(f"  - Total Documents: {sum(db[col].count_documents({}) for col in collections)}")
        
        client.close()
        
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")
        print("\n💡 Make sure MongoDB is running:")
        print("   - Windows: net start MongoDB")
        print("   - Or start MongoDB service from Services")

def show_data_schema():
    """Show the data schema for each collection"""
    print("\n📋 Data Schema Information")
    print("=" * 40)
    
    print("🚨 Threats Collection Schema:")
    print("  - _id: ObjectId (unique identifier)")
    print("  - date: String (date of threat)")
    print("  - time: String (time of threat)")
    print("  - city: String (city where threat occurred)")
    print("  - source: String (source platform: Twitter, Email, etc.)")
    print("  - message: String (threat message content)")
    print("  - label: String (AI prediction: Threat/Safe)")
    print("  - severity: String (HIGH/MEDIUM/LOW)")
    print("  - ai_prediction: Float (confidence score)")
    print("  - attack_datetime: Date (predicted attack time)")
    print("  - status: String (pending/investigating/resolved)")
    print("  - created_at: Date (when record was created)")
    print("  - updated_at: Date (when record was last updated)")
    print()
    
    print("👥 Users Collection Schema:")
    print("  - _id: ObjectId (unique identifier)")
    print("  - name: String (user's full name)")
    print("  - email: String (user's email - unique)")
    print("  - password: String (hashed password)")
    print("  - phone: String (user's phone number - unique)")
    print("  - verified: Boolean (phone verification status)")
    print("  - sms_alerts_enabled: Boolean (SMS alert preference)")
    print("  - call_alerts_enabled: Boolean (call alert preference)")
    print("  - otp: String (current OTP for verification)")
    print("  - otp_created_at: Date (when OTP was generated)")
    print("  - created_at: Date (when account was created)")
    print("  - updated_at: Date (when account was last updated)")
    print()
    
    print("🔔 Alerts Collection Schema:")
    print("  - _id: ObjectId (unique identifier)")
    print("  - threat_id: ObjectId (reference to threat)")
    print("  - user_id: ObjectId (reference to user)")
    print("  - alert_type: String (SMS/CALL)")
    print("  - status: String (sent/failed/pending)")
    print("  - message: String (alert message content)")
    print("  - created_at: Date (when alert was created)")
    print("  - sent_at: Date (when alert was sent)")

def show_file_locations():
    """Show where files are stored"""
    print("\n📁 File Storage Locations")
    print("=" * 30)
    
    print("🗄️  Database Files:")
    print("  - MongoDB Data: C:\\Program Files\\MongoDB\\Server\\8.0\\data\\")
    print("  - MongoDB Logs: C:\\Program Files\\MongoDB\\Server\\8.0\\log\\")
    print()
    
    print("🔧 Configuration Files:")
    print("  - Environment: backend/.env")
    print("  - Database Config: backend/config.py")
    print("  - Models: backend/models.py")
    print()
    
    print("🤖 AI Model Files:")
    print("  - Model: bomb_threat_detection/models/bomb_detection_model.h5")
    print("  - Tokenizer: bomb_threat_detection/models/tokenizer.pkl")
    print()
    
    print("📱 Frontend Files:")
    print("  - React App: frontend/src/")
    print("  - Build Files: frontend/build/")
    print("  - Node Modules: frontend/node_modules/")

if __name__ == "__main__":
    check_database_storage()
    show_data_schema()
    show_file_locations()
    
    print("\n" + "=" * 50)
    print("💡 To view your data in MongoDB Compass:")
    print("   1. Download MongoDB Compass")
    print("   2. Connect to: mongodb://localhost:27017")
    print("   3. Select database: bomb_threat_db")
    print("   4. Browse collections: threats, users, alerts")
