#!/usr/bin/env python3
"""
Twilio SMS Test Script for HaWk
This script tests your Twilio configuration and sends a test SMS.
"""

import os
import sys
from twilio.rest import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_twilio_setup():
    """Test Twilio configuration and send a test SMS"""
    print("🧪 Testing Twilio SMS Configuration")
    print("=" * 50)
    
    # Get credentials from environment
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    twilio_phone = os.getenv('TWILIO_PHONE_NUMBER')
    
    # Check if credentials are set
    if not account_sid or not auth_token or not twilio_phone:
        print("❌ Missing Twilio credentials in .env file")
        print("\nRequired environment variables:")
        print("- TWILIO_ACCOUNT_SID")
        print("- TWILIO_AUTH_TOKEN") 
        print("- TWILIO_PHONE_NUMBER")
        print("\nPlease check your .env file and follow the TWILIO_SETUP_GUIDE.md")
        return False
    
    print(f"✅ Account SID: {account_sid[:8]}...")
    print(f"✅ Auth Token: {'*' * len(auth_token)}")
    print(f"✅ Twilio Phone: {twilio_phone}")
    
    try:
        # Initialize Twilio client
        client = Client(account_sid, auth_token)
        print("✅ Twilio client initialized successfully")
        
        # Test phone number (you can change this)
        test_phone = input("\n📱 Enter your phone number to test SMS (with country code, e.g., +1234567890): ").strip()
        
        if not test_phone:
            print("❌ No phone number provided")
            return False
        
        # Ensure phone number starts with +
        if not test_phone.startswith('+'):
            test_phone = '+' + test_phone
        
        # Create test message
        message_body = "🧪 Test SMS from HaWk! Your Twilio integration is working correctly. 🎉"
        
        print(f"\n📤 Sending test SMS to {test_phone}...")
        
        # Send SMS
        message = client.messages.create(
            body=message_body,
            from_=twilio_phone,
            to=test_phone
        )
        
        print(f"✅ SMS sent successfully!")
        print(f"📨 Message SID: {message.sid}")
        print(f"📱 Status: {message.status}")
        print(f"💰 Cost: ${message.price if message.price else 'N/A'}")
        
        print(f"\n🎉 Twilio SMS is working! Check your phone for the test message.")
        return True
        
    except Exception as e:
        print(f"❌ Error sending SMS: {str(e)}")
        print("\nCommon issues:")
        print("1. Invalid phone number format")
        print("2. Insufficient account balance")
        print("3. Phone number not verified (trial accounts)")
        print("4. Invalid credentials")
        return False

def test_otp_function():
    """Test the OTP function from auth.py"""
    print("\n🔑 Testing OTP Function")
    print("=" * 30)
    
    try:
        from auth import send_otp_sms, generate_otp
        
        # Generate test OTP
        otp = generate_otp()
        print(f"✅ Generated OTP: {otp}")
        
        # Test phone number
        test_phone = input("\n📱 Enter phone number for OTP test (with country code): ").strip()
        
        if not test_phone:
            print("❌ No phone number provided")
            return False
        
        # Send OTP
        result = send_otp_sms(test_phone, otp)
        
        if result:
            print("✅ OTP sent successfully!")
            print(f"🔑 Your OTP: {otp}")
            return True
        else:
            print("❌ Failed to send OTP")
            return False
            
    except ImportError as e:
        print(f"❌ Could not import auth module: {e}")
        return False
    except Exception as e:
        print(f"❌ Error testing OTP function: {e}")
        return False

if __name__ == "__main__":
    print("🦅 HaWk Twilio SMS Test")
    print("=" * 30)
    
    # Test basic Twilio setup
    twilio_ok = test_twilio_setup()
    
    if twilio_ok:
        # Test OTP function
        otp_ok = test_otp_function()
        
        if otp_ok:
            print("\n🎉 All tests passed! Your SMS OTP system is ready!")
        else:
            print("\n⚠️  Twilio works but OTP function has issues")
    else:
        print("\n❌ Twilio setup needs attention")
        print("📖 Please follow the TWILIO_SETUP_GUIDE.md for detailed instructions")
    
    print("\n" + "=" * 50)
