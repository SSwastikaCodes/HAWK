import time
import random
from datetime import datetime, timedelta
import re
from models import db
import config

class DataIngestion:
    def __init__(self):
        self.keywords = config.Config.KEYWORDS
        self.sources = ['Twitter', 'Telegram', 'Email', 'Facebook', 'Instagram']
        self.cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 
                      'San Antonio', 'San Diego', 'Dallas', 'San Jose', 'Austin', 'Jacksonville',
                      'Fort Worth', 'Columbus', 'Charlotte', 'San Francisco', 'Indianapolis',
                      'Seattle', 'Denver', 'Washington', 'Boston', 'El Paso', 'Nashville',
                      'Detroit', 'Oklahoma City', 'Portland', 'Las Vegas', 'Memphis', 'Louisville']
        
        # Sample threat messages for simulation
        self.sample_threats = [
            "I will bomb the school tomorrow at 3 PM",
            "There's a bomb planted in the airport terminal",
            "I'm going to blow up the government building today",
            "Time bomb set for 2 hours from now at the train station",
            "IED placed near the hospital entrance",
            "Dynamite rigged to explode at the university",
            "C4 explosive hidden in the bus station",
            "I will detonate the bomb at the office building",
            "Grenade attack planned for the college campus",
            "Nuclear threat against the city center"
        ]
        
        # Sample safe messages
        self.sample_safe = [
            "Beautiful weather today, going for a walk",
            "Just finished my homework, time for dinner",
            "Watching a movie with friends tonight",
            "Planning a vacation to the beach",
            "Working on a new project at the office",
            "Meeting friends at the coffee shop",
            "Going to the gym after work",
            "Reading a book in the library",
            "Cooking dinner for the family",
            "Playing video games with my brother"
        ]
    
    def extract_city_from_message(self, message):
        """Extract city name from message if mentioned"""
        message_lower = message.lower()
        for city in self.cities:
            if city.lower() in message_lower:
                return city
        return None
    
    def extract_time_from_message(self, message):
        """Extract time information from message"""
        time_patterns = [
            r'(\d{1,2}):(\d{2})\s*(am|pm)?',
            r'at\s+(\d{1,2}):(\d{2})',
            r'(\d+)\s*hours?\s+from\s+now',
            r'(\d+)\s*minutes?\s+from\s+now'
        ]
        
        for pattern in time_patterns:
            match = re.search(pattern, message.lower())
            if match:
                return match.group(0)
        return None
    
    def contains_threat_keywords(self, message):
        """Check if message contains any threat-related keywords"""
        message_lower = message.lower()
        
        for category, keywords in self.keywords.items():
            for keyword in keywords:
                if keyword in message_lower:
                    return True
        return False
    
    def generate_synthetic_data(self):
        """Generate synthetic threat and safe data for testing"""
        threats_generated = 0
        safe_generated = 0
        
        # Generate 1-3 threats per cycle
        num_threats = random.randint(1, 3)
        for _ in range(num_threats):
            message = random.choice(self.sample_threats)
            if self.contains_threat_keywords(message):
                self.process_message(message, 'Simulated')
                threats_generated += 1
        
        # Generate 2-5 safe messages per cycle
        num_safe = random.randint(2, 5)
        for _ in range(num_safe):
            message = random.choice(self.sample_safe)
            if not self.contains_threat_keywords(message):
                self.process_message(message, 'Simulated')
                safe_generated += 1
        
        print(f"Generated {threats_generated} threats and {safe_generated} safe messages")
    
    def process_message(self, message, source):
        """Process a single message and store if it contains threats"""
        if not self.contains_threat_keywords(message):
            return
        
        # Extract information from message
        city = self.extract_city_from_message(message)
        time_info = self.extract_time_from_message(message)
        
        # Create threat document
        threat_data = {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'time': datetime.now().strftime('%H:%M:%S'),
            'city': city,
            'source': source,
            'message': message,
            'label': 'Potential Threat',
            'severity': 'Unknown',  # Will be updated by AI
            'status': 'New'
        }
        
        # Insert into database
        threat_id = db.insert_threat(threat_data)
        print(f"New threat detected and stored: {threat_id}")
        
        return threat_id
    
    def simulate_twitter_scraping(self):
        """Simulate scraping Twitter for threats"""
        print("Simulating Twitter scraping...")
        
        # Simulate finding threats on Twitter
        twitter_threats = [
            "Going to blow up the school tomorrow",
            "Bomb planted at the airport terminal 3",
            "IED hidden near the hospital entrance",
            "Time bomb set for 2 PM at the train station"
        ]
        
        for threat in twitter_threats:
            if random.random() < 0.3:  # 30% chance of finding each threat
                self.process_message(threat, 'Twitter')
    
    def simulate_telegram_scraping(self):
        """Simulate scraping Telegram channels for threats"""
        print("Simulating Telegram scraping...")
        
        telegram_threats = [
            "Dynamite rigged to explode at the university",
            "C4 explosive hidden in the bus station",
            "Grenade attack planned for the college campus",
            "Nuclear threat against the city center"
        ]
        
        for threat in telegram_threats:
            if random.random() < 0.2:  # 20% chance of finding each threat
                self.process_message(threat, 'Telegram')
    
    def simulate_email_monitoring(self):
        """Simulate monitoring emails for threats"""
        print("Simulating email monitoring...")
        
        email_threats = [
            "I will detonate the bomb at the office building",
            "Explosive device placed near the government building",
            "Threat against the shopping mall today",
            "Bomb threat for the subway system"
        ]
        
        for threat in email_threats:
            if random.random() < 0.25:  # 25% chance of finding each threat
                self.process_message(threat, 'Email')
    
    def run_scraping_cycle(self):
        """Run one complete scraping cycle"""
        print(f"\n=== Starting data ingestion cycle at {datetime.now()} ===")
        
        # Simulate different data sources
        self.simulate_twitter_scraping()
        self.simulate_telegram_scraping()
        self.simulate_email_monitoring()
        
        # Generate some synthetic data for testing
        self.generate_synthetic_data()
        
        print("=== Data ingestion cycle completed ===\n")
    
    def start_continuous_scraping(self):
        """Start continuous scraping in background"""
        print("Starting continuous data ingestion...")
        print(f"Scraping interval: {config.Config.SCRAPING_INTERVAL_MINUTES} minutes")
        
        while True:
            try:
                self.run_scraping_cycle()
                time.sleep(config.Config.SCRAPING_INTERVAL_MINUTES * 60)
            except KeyboardInterrupt:
                print("Data ingestion stopped by user")
                break
            except Exception as e:
                print(f"Error in data ingestion: {e}")
                time.sleep(60)  # Wait 1 minute before retrying

# Global data ingestion instance
data_ingestion = DataIngestion()

def start_data_ingestion():
    """Start the data ingestion process"""
    data_ingestion.start_continuous_scraping()

if __name__ == "__main__":
    # Test the data ingestion system
    print("Testing data ingestion system...")
    data_ingestion.run_scraping_cycle()
