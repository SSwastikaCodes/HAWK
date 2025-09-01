#!/usr/bin/env python3
"""
Quick Twilio Setup Script for HaWk
This script helps you set up Twilio credentials quickly.
"""

import os
from dotenv import load_dotenv

def setup_twilio_credentials():
    """Interactive setup for Twilio credentials"""
    print("🔧 HaWk Twilio Setup")
    print("=" * 30)
    print()
    
    # Load current .env file
    load_dotenv()
    
    print("📋 Current Twilio Configuration:")
    print(f"  Account SID: {os.getenv('TWILIO_ACCOUNT_SID', 'Not set')}")
    print(f"  Auth Token: {'*' * len(os.getenv('TWILIO_AUTH_TOKEN', '')) if os.getenv('TWILIO_AUTH_TOKEN') else 'Not set'}")
    print(f"  Phone Number: {os.getenv('TWILIO_PHONE_NUMBER', 'Not set')}")
    print()
    
    # Check if already configured
    account_sid = os.getenv('TWILIO_ACCOUNT_SID', '')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN', '')
    phone_number = os.getenv('TWILIO_PHONE_NUMBER', '')
    
    if (account_sid and auth_token and phone_number and 
        account_sid != 'your-twilio-account-sid' and 
        auth_token != 'your-twilio-auth-token' and 
        phone_number != '+1234567890'):
        
        print("✅ Twilio appears to be configured!")
        choice = input("Do you want to update the credentials? (y/n): ").lower()
        if choice != 'y':
            print("Keeping current configuration.")
            return
    
    print("🚀 Let's set up Twilio SMS for HaWk!")
    print()
    print("📖 You'll need:")
    print("  1. Twilio Account (free at https://www.twilio.com)")
    print("  2. Account SID (from Twilio Console)")
    print("  3. Auth Token (from Twilio Console)")
    print("  4. Phone Number (from Twilio Console)")
    print()
    
    # Get credentials from user
    print("🔑 Enter your Twilio credentials:")
    print()
    
    new_account_sid = input("Account SID (starts with AC...): ").strip()
    if not new_account_sid:
        print("❌ Account SID is required")
        return
    
    new_auth_token = input("Auth Token: ").strip()
    if not new_auth_token:
        print("❌ Auth Token is required")
        return
    
    new_phone_number = input("Twilio Phone Number (e.g., +1234567890): ").strip()
    if not new_phone_number:
        print("❌ Phone Number is required")
        return
    
    # Ensure phone number starts with +
    if not new_phone_number.startswith('+'):
        new_phone_number = '+' + new_phone_number
    
    # Update .env file
    env_file = '.env'
    env_content = []
    
    # Read existing .env file
    if os.path.exists(env_file):
        with open(env_file, 'r') as f:
            env_content = f.readlines()
    
    # Update or add Twilio credentials
    updated = False
    for i, line in enumerate(env_content):
        if line.startswith('TWILIO_ACCOUNT_SID='):
            env_content[i] = f'TWILIO_ACCOUNT_SID={new_account_sid}\n'
            updated = True
        elif line.startswith('TWILIO_AUTH_TOKEN='):
            env_content[i] = f'TWILIO_AUTH_TOKEN={new_auth_token}\n'
            updated = True
        elif line.startswith('TWILIO_PHONE_NUMBER='):
            env_content[i] = f'TWILIO_PHONE_NUMBER={new_phone_number}\n'
            updated = True
    
    # If not updated, add new lines
    if not updated:
        env_content.extend([
            '\n',
            '# Twilio Configuration\n',
            f'TWILIO_ACCOUNT_SID={new_account_sid}\n',
            f'TWILIO_AUTH_TOKEN={new_auth_token}\n',
            f'TWILIO_PHONE_NUMBER={new_phone_number}\n'
        ])
    
    # Write updated .env file
    with open(env_file, 'w') as f:
        f.writelines(env_content)
    
    print()
    print("✅ Twilio credentials saved to .env file!")
    print()
    print("🧪 Testing configuration...")
    
    # Test the configuration
    try:
        from twilio.rest import Client
        client = Client(new_account_sid, new_auth_token)
        
        # Get account info to verify credentials
        account = client.api.accounts(new_account_sid).fetch()
        print(f"✅ Twilio connection successful!")
        print(f"📊 Account: {account.friendly_name}")
        print(f"💰 Balance: ${account.balance}")
        
        # Test phone number
        test_phone = input("\n📱 Enter your phone number to test SMS (with country code): ").strip()
        if test_phone:
            if not test_phone.startswith('+'):
                test_phone = '+' + test_phone
            
            message = client.messages.create(
                body="🧪 Test SMS from HaWk! Your Twilio setup is working correctly. 🎉",
                from_=new_phone_number,
                to=test_phone
            )
            
            print(f"✅ Test SMS sent successfully!")
            print(f"📨 Message SID: {message.sid}")
            print("📱 Check your phone for the test message!")
        
    except Exception as e:
        print(f"❌ Error testing Twilio: {e}")
        print("💡 Please check your credentials and try again")
        return
    
    print()
    print("🎉 Twilio setup complete!")
    print("🔄 Restart your backend server to use the new configuration")
    print("   cd backend")
    print("   py app.py")

def show_quick_setup_guide():
    """Show quick setup guide"""
    print("\n📖 Quick Twilio Setup Guide")
    print("=" * 35)
    print()
    print("1. 🌐 Go to https://www.twilio.com")
    print("2. 📝 Sign up for a free account")
    print("3. 📱 Verify your phone number")
    print("4. 🔑 Go to Console: https://console.twilio.com")
    print("5. 📋 Copy your credentials:")
    print("   - Account SID (starts with AC...)")
    print("   - Auth Token (click 'Show')")
    print("   - Phone Number (from Phone Numbers section)")
    print("6. 🔧 Run this script: python setup_twilio.py")
    print()
    print("💰 Free Trial includes $15 credit (~1000 SMS messages)")

if __name__ == "__main__":
    show_quick_setup_guide()
    
    choice = input("\n🚀 Ready to set up Twilio? (y/n): ").lower()
    if choice == 'y':
        setup_twilio_credentials()
    else:
        print("💡 You can run this script anytime: python setup_twilio.py")
        print("📱 For now, OTP will work in development mode (shown in console)")
