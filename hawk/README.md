# HaWk - AI-Powered Bomb Threat Detection and Response System

A comprehensive full-stack web application that integrates AI models to identify, analyze, and manage potential bomb threats in real-time. The system features a public-facing threat detection interface and a secure dashboard for authorized response personnel.

## 🚀 Features

- **Real-time Threat Detection**: AI-powered analysis of messages for potential bomb threats
- **Multi-source Data Ingestion**: Automated monitoring of Twitter, Telegram, Email, and other channels
- **Secure Dashboard**: Protected interface for response personnel with threat management
- **Alert System**: SMS and voice call notifications for high-priority threats
- **User Authentication**: JWT-based authentication with OTP verification
- **Modern UI**: Cyberpunk-themed interface with real-time updates

## 🏗️ Architecture

### Backend (Flask)
- **app.py**: Main Flask application with API endpoints
- **config.py**: Configuration variables and settings
- **models.py**: MongoDB connection and data models
- **auth.py**: User authentication and OTP logic
- **data_ingestion.py**: Automated data scraping and monitoring
- **ai_interface.py**: AI model integration and threat prediction
- **alert_system.py**: SMS and voice call alert functionality

### Frontend (React)
- **Single-file Architecture**: All components in App.jsx
- **TailwindCSS**: Modern styling with cyberpunk theme
- **Real-time Updates**: Polling-based threat data updates
- **Responsive Design**: Mobile-friendly interface

### Database (MongoDB)
- **Threats Collection**: Stores all detected threats with AI analysis
- **Users Collection**: User accounts and preferences
- **Alerts Collection**: Alert configuration and history

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- MongoDB
- Git

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up MongoDB**:
   - Install and start MongoDB
   - Create database: `bomb_threat_db`
   - Update connection string in `config.py` if needed

5. **Configure environment variables** (optional):
   ```bash
   export SECRET_KEY="your-secret-key"
   export JWT_SECRET_KEY="your-jwt-secret"
   export MONGODB_URI="mongodb://localhost:27017/bomb_threat_db"
   ```

6. **Start the backend server**:
   ```bash
   python app.py
   ```

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm start
   ```

## 📡 API Endpoints

### Authentication
- `POST /api/register` - Register new user
- `POST /api/login` - User login
- `POST /api/verify-otp` - Verify phone number OTP

### Threat Management
- `POST /api/predict-manual` - Manual threat prediction
- `GET /api/threats` - Get all threats (protected)
- `PUT /api/threats/<id>/status` - Update threat status (protected)

### User Management
- `GET /api/user/profile` - Get user profile (protected)
- `PUT /api/alerts/toggle` - Update alert preferences (protected)

## 🔧 Configuration

### Backend Configuration (`config.py`)
- **MongoDB**: Database connection settings
- **JWT**: Token configuration
- **AI Model**: Model paths and parameters
- **Alert System**: Twilio configuration (placeholder)
- **Data Ingestion**: Scraping intervals and keywords

### Frontend Configuration
- **API Base URL**: Backend server endpoint
- **Styling**: TailwindCSS configuration
- **Components**: All in single App.jsx file

## 🎯 Usage

### Public Interface
1. Visit the landing page
2. Click "Start Tracking" to access the chat interface
3. Enter messages for AI threat analysis
4. View real-time predictions and confidence scores

### Response Personnel Dashboard
1. Click "Login" on the landing page
2. Register with name, email, password, and phone number
3. Verify phone number with OTP
4. Access the secure dashboard with:
   - Real-time threat monitoring
   - Status management
   - Alert preferences
   - User profile management

## 🔍 AI Model Integration

The system integrates with the existing bomb threat detection model:
- **Model Path**: `bomb_threat_detection/models/bomb_detection_model.h5`
- **Tokenizer**: `bomb_threat_detection/models/tokenizer.pkl`
- **Fallback**: Keyword-based detection if model unavailable
- **Features**: Confidence scoring, severity classification, datetime extraction

## 📊 Data Flow

1. **Data Ingestion**: Automated scraping every 5 minutes
2. **AI Processing**: Real-time threat analysis
3. **Database Storage**: MongoDB document storage
4. **Alert Triggering**: SMS/call alerts for high-priority threats
5. **Dashboard Updates**: Real-time UI updates via polling

## 🚨 Alert System

### SMS Alerts
- Triggered for all detected threats
- Includes threat details and location
- Configurable per user

### Voice Calls
- Triggered for threats with imminent attack times (< 24 hours)
- Automated voice script with threat details
- Configurable per user

## 🔒 Security Features

- **JWT Authentication**: Secure token-based authentication
- **OTP Verification**: Phone number verification for registration
- **Protected Routes**: Dashboard access requires authentication
- **Input Validation**: Server-side validation for all inputs
- **CORS Configuration**: Controlled cross-origin requests

## 🎨 UI/UX Features

- **Cyberpunk Theme**: Dark theme with neon accents
- **Responsive Design**: Mobile-friendly interface
- **Real-time Updates**: Live threat monitoring
- **Interactive Elements**: Hover effects and animations
- **Loading States**: User feedback during operations

## 🧪 Testing

### Backend Testing
```bash
cd backend
python -m pytest tests/
```

### Frontend Testing
```bash
cd frontend
npm test
```

## 📈 Performance

- **Real-time Processing**: < 2 second response time
- **Scalable Architecture**: MongoDB for data storage
- **Efficient Polling**: 30-second dashboard updates
- **Background Processing**: Separate threads for data ingestion

## 🔮 Future Enhancements

- **WebSocket Integration**: Real-time bidirectional communication
- **Advanced AI Models**: Multi-model ensemble predictions
- **Geographic Mapping**: Threat location visualization
- **Mobile App**: Native mobile application
- **API Rate Limiting**: Enhanced security measures

## 📝 License

This project is developed for educational and demonstration purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📞 Support

For support and questions, please contact the development team.

---

**⚠️ Disclaimer**: This system is designed for educational and demonstration purposes. In production environments, ensure proper security measures, compliance with local regulations, and integration with appropriate law enforcement systems.
