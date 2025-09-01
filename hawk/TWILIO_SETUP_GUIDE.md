# 📱 Twilio SMS Setup Guide for HaWk

This guide will help you set up Twilio SMS service to send real OTP codes to mobile numbers.

## 🚀 **Step 1: Create Twilio Account**

1. **Go to Twilio**: Visit [https://www.twilio.com](https://www.twilio.com)
2. **Sign Up**: Create a free account
3. **Verify Phone**: Verify your phone number during signup
4. **Complete Setup**: Follow the onboarding process

## 🔑 **Step 2: Get Your Twilio Credentials**

1. **Go to Console**: After login, go to [Twilio Console](https://console.twilio.com)
2. **Find Your Credentials**:
   - **Account SID**: Found on the main dashboard
   - **Auth Token**: Click "Show" to reveal your auth token
   - **Phone Number**: Go to Phone Numbers → Manage → Active numbers

## 📞 **Step 3: Get a Twilio Phone Number**

1. **Navigate**: Go to Phone Numbers → Manage → Buy a number
2. **Choose**: Select a phone number (free trial accounts get one free number)
3. **Configure**: Set up the number for SMS messaging
4. **Note**: Copy the phone number (format: +1234567890)

## ⚙️ **Step 4: Configure Your Environment**

1. **Open**: `backend/.env` file
2. **Update** with your Twilio credentials:

```env
# Twilio Configuration
TWILIO_ACCOUNT_SID=your_actual_account_sid_here
TWILIO_AUTH_TOKEN=your_actual_auth_token_here
TWILIO_PHONE_NUMBER=+1234567890
```

## 🧪 **Step 5: Test Your Setup**

1. **Start the backend server**:
   ```bash
   cd backend
   .\venv\Scripts\Activate.ps1
   py app.py
   ```

2. **Register a new user** with your real phone number
3. **Check your phone** for the SMS with OTP code
4. **Enter the OTP** in the verification form

## 💰 **Pricing Information**

- **Free Trial**: $15 credit (enough for ~1000 SMS messages)
- **SMS Cost**: ~$0.0075 per SMS in the US
- **International**: Varies by country

## 🔧 **Troubleshooting**

### **Common Issues:**

1. **"Invalid Phone Number"**:
   - Ensure phone number includes country code (e.g., +1 for US)
   - Format: +1234567890

2. **"Authentication Failed"**:
   - Double-check Account SID and Auth Token
   - Make sure there are no extra spaces in .env file

3. **"Phone Number Not Verified"**:
   - In trial mode, you can only send to verified phone numbers
   - Add your phone number in Twilio Console → Phone Numbers → Verified Caller IDs

4. **"Insufficient Funds"**:
   - Check your Twilio account balance
   - Add funds if needed

### **Development Mode:**
If SMS fails, the system will:
- Print the OTP to console
- Show it in browser alert
- Continue working for testing

## 📋 **Phone Number Formats**

| Country | Format | Example |
|---------|--------|---------|
| USA/Canada | +1XXXXXXXXXX | +15551234567 |
| UK | +44XXXXXXXXX | +447911123456 |
| India | +91XXXXXXXXXX | +919876543210 |
| Australia | +61XXXXXXXXX | +61412345678 |

## 🛡️ **Security Notes**

- **Never commit** your .env file to version control
- **Keep credentials secure** and don't share them
- **Use environment variables** in production
- **Monitor usage** to prevent abuse

## 🎯 **Production Deployment**

For production:
1. **Upgrade Twilio account** from trial
2. **Use environment variables** instead of .env file
3. **Set up webhooks** for delivery status
4. **Implement rate limiting** for OTP requests
5. **Add logging** for SMS delivery tracking

## 📞 **Support**

- **Twilio Docs**: [https://www.twilio.com/docs](https://www.twilio.com/docs)
- **SMS API**: [https://www.twilio.com/docs/sms](https://www.twilio.com/docs/sms)
- **Support**: Available through Twilio Console

---

**Ready to test?** Start your servers and try registering with your real phone number! 📱✨
