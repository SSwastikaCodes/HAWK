import re
from datetime import datetime, timedelta
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle
import os
from models import db
import config

class AIThreatDetector:
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.load_model()
    
    def load_model(self):
        """Load the pre-trained model and tokenizer"""
        try:
            self.model = load_model(config.Config.MODEL_PATH)
            with open(config.Config.TOKENIZER_PATH, "rb") as f:
                self.tokenizer = pickle.load(f)
            print("AI model loaded successfully")
        except Exception as e:
            print(f"Error loading AI model: {e}")
            self.model = None
            self.tokenizer = None
    
    def predict_threat(self, message):
        """
        Predict threat level for a given message
        Returns: (prediction, confidence, severity)
        """
        if not self.model or not self.tokenizer:
            # Fallback to keyword-based detection if model is not available
            return self.keyword_based_detection(message)
        
        try:
            # Preprocess text
            text = message.lower()
            seq = self.tokenizer.texts_to_sequences([text])
            padded = pad_sequences(seq, maxlen=config.Config.MAX_SEQUENCE_LENGTH, padding='post')
            
            # Make prediction
            pred = self.model.predict(padded)[0][0]
            confidence = float(pred)
            
            # Determine prediction and severity
            if pred >= 0.8:
                prediction = "High Threat"
                severity = "High"
            elif pred >= 0.6:
                prediction = "Medium Threat"
                severity = "Medium"
            elif pred >= 0.4:
                prediction = "Low Threat"
                severity = "Low"
            else:
                prediction = "Safe"
                severity = "None"
            
            return prediction, confidence, severity
            
        except Exception as e:
            print(f"Error in AI prediction: {e}")
            return self.keyword_based_detection(message)
    
    def keyword_based_detection(self, message):
        """
        Fallback keyword-based threat detection
        """
        text = message.lower()
        threat_score = 0
        
        # Check for explosive keywords
        for keyword in config.Config.KEYWORDS['explosives']:
            if keyword in text:
                threat_score += 3
        
        # Check for action keywords
        for keyword in config.Config.KEYWORDS['actions']:
            if keyword in text:
                threat_score += 2
        
        # Check for threat keywords
        for keyword in config.Config.KEYWORDS['threats']:
            if keyword in text:
                threat_score += 2
        
        # Check for target keywords
        for keyword in config.Config.KEYWORDS['targets']:
            if keyword in text:
                threat_score += 1
        
        # Check for urgency keywords
        for keyword in config.Config.KEYWORDS['urgency']:
            if keyword in text:
                threat_score += 1
        
        # Determine prediction based on score
        if threat_score >= 8:
            return "High Threat", 0.9, "High"
        elif threat_score >= 5:
            return "Medium Threat", 0.7, "Medium"
        elif threat_score >= 2:
            return "Low Threat", 0.5, "Low"
        else:
            return "Safe", 0.1, "None"
    
    def extract_attack_datetime(self, message):
        """
        Extract potential attack datetime from message
        Returns datetime object or None
        """
        text = message.lower()
        now = datetime.now()
        
        # Patterns for time extraction
        patterns = [
            r'today at (\d{1,2}):(\d{2})',
            r'tomorrow at (\d{1,2}):(\d{2})',
            r'in (\d+) minutes',
            r'in (\d+) hours',
            r'at (\d{1,2}):(\d{2})',
            r'(\d{1,2})/(\d{1,2})/(\d{4}) at (\d{1,2}):(\d{2})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                try:
                    if 'today' in pattern:
                        hour, minute = int(match.group(1)), int(match.group(2))
                        attack_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
                        if attack_time <= now:
                            attack_time += timedelta(days=1)
                        return attack_time
                    
                    elif 'tomorrow' in pattern:
                        hour, minute = int(match.group(1)), int(match.group(2))
                        attack_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0) + timedelta(days=1)
                        return attack_time
                    
                    elif 'minutes' in pattern:
                        minutes = int(match.group(1))
                        return now + timedelta(minutes=minutes)
                    
                    elif 'hours' in pattern:
                        hours = int(match.group(1))
                        return now + timedelta(hours=hours)
                    
                    elif 'at' in pattern and '/' not in pattern:
                        hour, minute = int(match.group(1)), int(match.group(2))
                        attack_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
                        if attack_time <= now:
                            attack_time += timedelta(days=1)
                        return attack_time
                    
                    elif '/' in pattern:
                        month, day, year, hour, minute = map(int, match.groups())
                        return datetime(year, month, day, hour, minute)
                        
                except (ValueError, IndexError):
                    continue
        
        return None

# Global AI detector instance
ai_detector = AIThreatDetector()

def process_new_threats():
    """
    Process all unprocessed threats through AI model
    """
    unprocessed_threats = db.get_unprocessed_threats()
    
    for threat in unprocessed_threats:
        try:
            # Get AI prediction
            prediction, confidence, severity = ai_detector.predict_threat(threat['message'])
            
            # Extract attack datetime
            attack_datetime = ai_detector.extract_attack_datetime(threat['message'])
            
            # Update threat with AI results
            db.update_threat_ai_prediction(
                threat['_id'], 
                {
                    'prediction': prediction,
                    'confidence': confidence,
                    'severity': severity
                },
                attack_datetime
            )
            
            print(f"Processed threat {threat['_id']}: {prediction} (confidence: {confidence:.2f})")
            
        except Exception as e:
            print(f"Error processing threat {threat['_id']}: {e}")

def predict_threat(message):
    """
    Public interface for threat prediction
    Used by the manual prediction endpoint
    """
    return ai_detector.predict_threat(message)
