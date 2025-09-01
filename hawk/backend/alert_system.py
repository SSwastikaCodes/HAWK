from datetime import datetime, timedelta
from models import db
import config

def send_sms_alert(phone_number, message):
    """
    Placeholder function for sending SMS alerts
    In production, this would integrate with Twilio or similar service
    """
    print(f"SMS Alert sent to {phone_number}: {message}")
    return True

def make_voice_call(phone_number, message):
    """
    Placeholder function for making voice calls
    In production, this would integrate with Twilio Voice API
    """
    print(f"Voice call made to {phone_number}: {message}")
    return True

def format_threat_alert(threat_data):
    """
    Format threat data into a readable alert message
    """
    message = f"🚨 BOMB THREAT ALERT 🚨\n\n"
    message += f"Date: {threat_data.get('date', 'Unknown')}\n"
    message += f"Time: {threat_data.get('time', 'Unknown')}\n"
    message += f"Location: {threat_data.get('city', 'Unknown')}\n"
    message += f"Source: {threat_data.get('source', 'Unknown')}\n"
    message += f"Severity: {threat_data.get('severity', 'Unknown')}\n"
    
    if threat_data.get('attack_datetime'):
        message += f"Threatened Attack Time: {threat_data['attack_datetime']}\n"
    
    message += f"\nMessage: {threat_data.get('message', 'No message')}\n"
    
    if threat_data.get('ai_prediction'):
        ai_pred = threat_data['ai_prediction']
        if isinstance(ai_pred, dict):
            message += f"\nAI Analysis:\n"
            message += f"Prediction: {ai_pred.get('prediction', 'Unknown')}\n"
            message += f"Confidence: {ai_pred.get('confidence', 0):.2f}\n"
    
    message += f"\nPlease investigate immediately!"
    return message

def format_voice_call_script(threat_data):
    """
    Format threat data into a voice call script
    """
    script = f"Hello, this is an automated bomb threat alert. "
    script += f"A {threat_data.get('severity', 'unknown')} level threat has been detected. "
    script += f"The threat was received from {threat_data.get('source', 'unknown source')} "
    script += f"at {threat_data.get('time', 'unknown time')}. "
    
    if threat_data.get('city'):
        script += f"The location mentioned is {threat_data['city']}. "
    
    if threat_data.get('attack_datetime'):
        script += f"The threatened attack time is {threat_data['attack_datetime']}. "
    
    script += f"Please check the dashboard for full details and take immediate action. "
    script += f"This is an automated message. Goodbye."
    
    return script

def trigger_alerts(threat_data):
    """
    Trigger appropriate alerts based on threat data
    """
    ai_prediction = threat_data.get('ai_prediction', {})
    
    # Check if AI detected a threat
    if isinstance(ai_prediction, dict):
        prediction = ai_prediction.get('prediction', '')
        is_threat = any(keyword in prediction.lower() for keyword in ['threat', 'high', 'medium', 'low'])
    else:
        is_threat = False
    
    if not is_threat:
        print(f"No threat detected for message: {threat_data.get('message', '')[:50]}...")
        return
    
    print(f"Threat detected! Triggering alerts...")
    
    # Get users with SMS alerts enabled
    sms_users = db.get_users_with_alerts_enabled('sms')
    call_users = db.get_users_with_alerts_enabled('call')
    
    # Format alert message
    alert_message = format_threat_alert(threat_data)
    voice_script = format_voice_call_script(threat_data)
    
    # Send SMS alerts
    for user in sms_users:
        try:
            send_sms_alert(user['phone'], alert_message)
            print(f"SMS alert sent to {user['name']} ({user['phone']})")
        except Exception as e:
            print(f"Failed to send SMS to {user['phone']}: {e}")
    
    # Check if attack is within 24 hours for voice calls
    attack_datetime = threat_data.get('attack_datetime')
    should_make_calls = False
    
    if attack_datetime:
        if isinstance(attack_datetime, str):
            try:
                attack_datetime = datetime.fromisoformat(attack_datetime.replace('Z', '+00:00'))
            except:
                attack_datetime = None
        
        if attack_datetime:
            time_diff = attack_datetime - datetime.now()
            should_make_calls = time_diff <= timedelta(hours=24) and time_diff > timedelta(0)
    
    # Make voice calls if attack is imminent
    if should_make_calls:
        print(f"Attack is imminent! Making voice calls...")
        for user in call_users:
            try:
                make_voice_call(user['phone'], voice_script)
                print(f"Voice call made to {user['name']} ({user['phone']})")
            except Exception as e:
                print(f"Failed to make voice call to {user['phone']}: {e}")
    else:
        print(f"Attack not imminent, skipping voice calls")

def test_alert_system():
    """
    Test function for the alert system
    """
    test_threat = {
        'date': '2024-01-15',
        'time': '14:30',
        'city': 'New York',
        'source': 'Twitter',
        'message': 'I will bomb the school tomorrow at 3 PM',
        'severity': 'High',
        'ai_prediction': {
            'prediction': 'High Threat',
            'confidence': 0.95,
            'severity': 'High'
        },
        'attack_datetime': datetime.now() + timedelta(hours=2)
    }
    
    print("Testing alert system...")
    trigger_alerts(test_threat)

if __name__ == "__main__":
    test_alert_system()
