import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './index.css';

// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// Main App Component
function App() {
  const [view, setView] = useState('main');
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  // Check for existing token on app load
  useEffect(() => {
    const token = localStorage.getItem('token');
    if (token) {
      // Verify token and get user data
      axios.get(`${API_BASE_URL}/user/profile`, {
        headers: { Authorization: `Bearer ${token}` }
      })
      .then(response => {
        if (response.data.success) {
          setUser(response.data.user);
        }
      })
      .catch(() => {
        localStorage.removeItem('token');
      });
    }
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('token');
    setUser(null);
    setView('main');
  };

  const renderView = () => {
    switch (view) {
      case 'main':
        return <MainPage onStartTracking={() => setView('chat')} onLogin={() => setView('login')} />;
      case 'chat':
        return <ChatInterface onBack={() => setView('main')} />;
      case 'login':
        return <LoginSignup onBack={() => setView('main')} onLoginSuccess={(userData) => {
          setUser(userData);
          setView('dashboard');
        }} />;
      case 'dashboard':
        return <ThreatDashboard user={user} onLogout={handleLogout} />;
      default:
        return <MainPage onStartTracking={() => setView('chat')} onLogin={() => setView('login')} />;
    }
  };

  return (
    <div className="min-h-screen bg-primary-bg text-text-primary">
      {renderView()}
    </div>
  );
}

// MainPage Component - Landing page recreating ACM theme
function MainPage({ onStartTracking, onLogin }) {
  return (
    <div className="min-h-screen relative overflow-hidden">
      {/* Cyber Background */}
      <div className="absolute inset-0 z-0">
        <div className="absolute inset-0 bg-gradient-to-br from-primary-bg to-secondary-bg"></div>
        <div 
          className="absolute inset-0 opacity-10"
          style={{
            backgroundImage: `
              linear-gradient(rgba(0, 212, 255, 0.1) 1px, transparent 1px),
              linear-gradient(90deg, rgba(0, 212, 255, 0.1) 1px, transparent 1px)
            `,
            backgroundSize: '50px 50px',
            animation: 'grid-move 20s linear infinite'
          }}
        ></div>
        <div className="absolute top-1/2 left-1/2 w-96 h-96 border border-accent-blue/30 rounded-full transform -translate-x-1/2 -translate-y-1/2 animate-radar-sweep"></div>
      </div>

      {/* Navigation */}
      <nav className="relative z-10 bg-primary-bg/95 backdrop-blur-sm border-b border-border-color">
        <div className="max-w-6xl mx-auto px-5 py-4 flex justify-between items-center">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-accent-blue rounded-lg flex items-center justify-center text-primary-bg text-xl shadow-glow-blue">
              🦅
            </div>
            <span className="font-orbitron text-2xl font-bold text-accent-blue">HaWk</span>
          </div>
          <div className="flex gap-8">
            <a href="#home" className="text-text-secondary hover:text-accent-blue transition-colors">Home</a>
            <a href="#features" className="text-text-secondary hover:text-accent-blue transition-colors">Features</a>
            <a href="#dashboard" className="text-text-secondary hover:text-accent-blue transition-colors">Dashboard</a>
            <a href="#about" className="text-text-secondary hover:text-accent-blue transition-colors">About</a>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section id="home" className="relative z-10 min-h-screen flex items-center justify-center px-5 pt-20">
        <div className="text-center max-w-4xl">
          {/* Logo */}
          <div className="mb-8">
            <div className="relative inline-block">
              <div className="w-32 h-32 bg-gradient-to-br from-accent-blue to-accent-green rounded-full flex items-center justify-center text-4xl text-primary-bg mx-auto relative z-10">
                🦅
              </div>
              <div className="absolute -inset-5 bg-accent-blue/30 rounded-full animate-glow-pulse"></div>
            </div>
          </div>

          {/* Title */}
          <h1 className="font-orbitron text-6xl font-black mb-5">
            <span className="glitch-text" data-text="HaWk">HaWk</span>
          </h1>

          {/* Subtitle */}
          <h2 className="text-2xl text-text-secondary mb-5 font-normal">
            Detecting & Tracking Hoax Bomb Threats Across Digital Channels
          </h2>

          {/* Description */}
          <p className="text-lg text-accent-blue mb-10 font-medium typing-text">
            Real-time monitoring • AI-powered detection • Secure insights
          </p>

          {/* Buttons */}
          <div className="flex gap-5 justify-center flex-wrap">
            <button 
              onClick={onStartTracking}
              className="relative px-8 py-4 bg-gradient-to-r from-accent-blue to-accent-green text-primary-bg font-semibold rounded-lg hover:-translate-y-1 hover:shadow-lg transition-all duration-300 overflow-hidden"
            >
              <span className="relative z-10">Start Tracking</span>
              <div className="btn-glow"></div>
            </button>
            <button 
              onClick={onLogin}
              className="relative px-8 py-4 bg-transparent text-accent-blue border-2 border-accent-blue font-semibold rounded-lg hover:-translate-y-1 hover:shadow-lg transition-all duration-300 overflow-hidden"
            >
              <span className="relative z-10">Login</span>
              <div className="btn-glow"></div>
            </button>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="relative z-10 py-24 bg-secondary-bg">
        <div className="max-w-6xl mx-auto px-5">
          <div className="text-center mb-16">
            <h2 className="font-orbitron text-4xl font-bold text-text-primary mb-5">Advanced Security Features</h2>
            <p className="text-lg text-text-secondary max-w-2xl mx-auto">Cutting-edge technology for comprehensive threat detection</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {[
              {
                icon: '📡',
                title: 'Real-time Threat Monitoring',
                description: 'Continuous surveillance across all digital channels with instant threat identification and alert systems.'
              },
              {
                icon: '🧠',
                title: 'AI-Powered Detection',
                description: 'Advanced machine learning algorithms that adapt and improve threat detection accuracy over time.'
              },
              {
                icon: '🌐',
                title: 'Digital Channel Analysis',
                description: 'Comprehensive monitoring of social media, forums, and communication platforms for suspicious activity.'
              },
              {
                icon: '🛡️',
                title: 'Secure Reporting Dashboard',
                description: 'Encrypted reporting system with real-time analytics and threat intelligence sharing capabilities.'
              }
            ].map((feature, index) => (
              <div key={index} className="relative bg-card-bg p-8 rounded-2xl border border-border-color text-center transition-all duration-300 hover:-translate-y-2 hover:border-accent-blue hover:shadow-lg overflow-hidden">
                <div className="w-20 h-20 bg-gradient-to-br from-accent-blue to-accent-green rounded-full flex items-center justify-center text-3xl text-primary-bg mx-auto mb-6">
                  {feature.icon}
                </div>
                <h3 className="text-xl font-semibold mb-4 text-text-primary">{feature.title}</h3>
                <p className="text-text-secondary leading-relaxed">{feature.description}</p>
                <div className="feature-card"></div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Dashboard Preview Section */}
      <section id="dashboard" className="relative z-10 py-24 bg-primary-bg">
        <div className="max-w-6xl mx-auto px-5">
          <div className="text-center mb-16">
            <h2 className="font-orbitron text-4xl font-bold text-text-primary mb-5">Live Threat Dashboard</h2>
            <p className="text-lg text-text-secondary">Real-time monitoring and analysis interface</p>
          </div>

          <div className="bg-card-bg rounded-3xl border border-border-color overflow-hidden shadow-2xl hover:-translate-y-1 hover:border-accent-blue hover:shadow-glow-blue transition-all duration-300">
            <div className="bg-secondary-bg px-8 py-5 flex justify-between items-center border-b border-border-color">
              <div className="flex items-center gap-3">
                <div className="w-3 h-3 bg-accent-green rounded-full animate-status-pulse"></div>
                <span className="text-sm font-semibold text-accent-green font-orbitron">SYSTEM ACTIVE</span>
              </div>
              <div className="flex gap-3">
                <button className="w-9 h-9 bg-transparent border border-border-color rounded-md text-text-secondary hover:border-accent-blue hover:text-accent-blue hover:bg-accent-blue/10 transition-all">
                  ⚡
                </button>
                <button className="w-9 h-9 bg-transparent border border-border-color rounded-md text-text-secondary hover:border-accent-blue hover:text-accent-blue hover:bg-accent-blue/10 transition-all">
                  ⚙️
                </button>
              </div>
            </div>

            <div className="p-8 grid grid-cols-1 lg:grid-cols-2 gap-8">
              <div className="bg-secondary-bg p-6 rounded-xl border border-border-color">
                <div className="text-lg font-semibold text-text-primary mb-5 text-center">Threat Activity</div>
                <div className="h-40 relative flex items-center justify-center">
                  <div className="absolute w-full h-0.5 bg-gradient-to-r from-accent-blue to-accent-green rounded-full"></div>
                  <div className="absolute w-2 h-2 bg-accent-blue rounded-full top-1/4 left-1/4 animate-point-glow"></div>
                  <div className="absolute w-2 h-2 bg-accent-blue rounded-full top-1/2 left-1/2 animate-point-glow" style={{animationDelay: '0.5s'}}></div>
                  <div className="absolute w-2 h-2 bg-accent-blue rounded-full top-3/4 left-3/4 animate-point-glow" style={{animationDelay: '1s'}}></div>
                </div>
              </div>

              <div className="bg-secondary-bg p-6 rounded-xl border border-border-color">
                <div className="text-lg font-semibold text-text-primary mb-5 text-center">Live Feed</div>
                <div className="space-y-4">
                  {[
                    { time: '14:32:15', event: 'Threat detected in #general', severity: 'HIGH' },
                    { time: '14:31:42', event: 'Scanning social media platforms', severity: 'LOW' },
                    { time: '14:30:18', event: 'AI model updated successfully', severity: 'INFO' }
                  ].map((item, index) => (
                    <div key={index} className="flex items-center gap-4 p-3 bg-white/5 rounded-lg border-l-4 border-accent-blue">
                      <span className="text-xs text-text-muted font-orbitron min-w-16">{item.time}</span>
                      <span className="flex-1 text-sm text-text-secondary">{item.event}</span>
                      <span className={`px-2 py-1 rounded text-xs font-semibold uppercase font-orbitron ${
                        item.severity === 'HIGH' ? 'bg-accent-red/20 text-accent-red' :
                        item.severity === 'LOW' ? 'bg-accent-green/20 text-accent-green' :
                        'bg-accent-blue/20 text-accent-blue'
                      }`}>
                        {item.severity}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* About Section */}
      <section id="about" className="relative z-10 py-24 bg-secondary-bg">
        <div className="max-w-6xl mx-auto px-5">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
            <div>
              <h2 className="font-orbitron text-4xl font-bold text-text-primary mb-6">Our Mission</h2>
              <p className="text-text-secondary mb-5 leading-relaxed">
                HaWk was born from a critical need to protect communities from the growing threat of hoax bomb threats 
                circulating across digital channels. Our advanced cybersecurity platform combines cutting-edge AI technology 
                with real-time monitoring to identify, track, and neutralize these threats before they can cause panic or harm.
              </p>
              <p className="text-text-secondary mb-10 leading-relaxed">
                We believe that digital security is human security. By leveraging machine learning algorithms and 
                comprehensive threat intelligence, HaWk provides law enforcement and security professionals with the 
                tools they need to maintain public safety in an increasingly connected world.
              </p>

              <div className="grid grid-cols-3 gap-8">
                {[
                  { number: '99.7%', label: 'Detection Accuracy' },
                  { number: '<2s', label: 'Response Time' },
                  { number: '24/7', label: 'Monitoring' }
                ].map((stat, index) => (
                  <div key={index} className="text-center p-5 bg-card-bg rounded-xl border border-border-color hover:border-accent-blue hover:-translate-y-1 transition-all">
                    <div className="font-orbitron text-3xl font-bold text-accent-blue mb-2">{stat.number}</div>
                    <div className="text-sm text-text-secondary font-medium">{stat.label}</div>
                  </div>
                ))}
              </div>
            </div>

            <div className="relative h-96 flex items-center justify-center">
              <div className="relative w-80 h-80">
                <div className="absolute w-full h-0.5 bg-accent-blue top-1/2 left-0 transform -translate-y-1/2"></div>
                <div className="absolute w-0.5 h-full bg-accent-blue left-1/2 top-0 transform -translate-x-1/2"></div>
                <div className="absolute w-40 h-0.5 bg-accent-blue top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 rotate-45"></div>
                <div className="absolute w-3 h-3 bg-accent-green rounded-full top-1/4 left-1/4 animate-node-pulse"></div>
                <div className="absolute w-3 h-3 bg-accent-green rounded-full bottom-1/4 right-1/4 animate-node-pulse" style={{animationDelay: '1s'}}></div>
                <div className="absolute w-3 h-3 bg-accent-green rounded-full top-1/2 left-1/2 animate-node-pulse" style={{animationDelay: '2s'}}></div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="relative z-10 bg-primary-bg py-16 border-t border-border-color">
        <div className="max-w-6xl mx-auto px-5">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-10 mb-10">
            <div>
              <div className="flex items-center gap-3 mb-4">
                <div className="w-8 h-8 bg-accent-blue rounded-lg flex items-center justify-center text-primary-bg text-sm">
                  🦅
                </div>
                <span className="font-orbitron text-xl font-bold text-accent-blue">HaWk</span>
              </div>
              <p className="text-text-secondary">Advanced cybersecurity for a safer digital world</p>
            </div>
            <div>
              <h4 className="text-text-primary mb-5 text-lg">Quick Links</h4>
              <ul className="space-y-2">
                <li><a href="#home" className="text-text-secondary hover:text-accent-blue transition-colors">Home</a></li>
                <li><a href="#features" className="text-text-secondary hover:text-accent-blue transition-colors">Features</a></li>
                <li><a href="#dashboard" className="text-text-secondary hover:text-accent-blue transition-colors">Dashboard</a></li>
                <li><a href="#about" className="text-text-secondary hover:text-accent-blue transition-colors">About</a></li>
              </ul>
            </div>
            <div>
              <h4 className="text-text-primary mb-5 text-lg">Connect</h4>
              <ul className="space-y-2">
                <li><a href="#contact" className="text-text-secondary hover:text-accent-blue transition-colors">Contact</a></li>
                <li><a href="#github" className="text-text-secondary hover:text-accent-blue transition-colors">GitHub</a></li>
                <li><a href="#privacy" className="text-text-secondary hover:text-accent-blue transition-colors">Privacy</a></li>
              </ul>
            </div>
          </div>
          <div className="flex justify-between items-center pt-8 border-t border-border-color flex-wrap gap-5">
            <div className="text-accent-green font-semibold">Made with ❤️ at Hackathon</div>
            <div className="text-text-muted text-sm">© 2024 HaWk. All rights reserved.</div>
          </div>
        </div>
      </footer>
    </div>
  );
}

// ChatInterface Component
function ChatInterface({ onBack }) {
  const [message, setMessage] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!message.trim()) return;

    const userMessage = { type: 'user', content: message, timestamp: new Date() };
    setChatHistory(prev => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await axios.post(`${API_BASE_URL}/predict-manual`, {
        message: message
      });

      if (response.data.success) {
        const aiMessage = {
          type: 'ai',
          content: `Prediction: ${response.data.prediction}`,
          confidence: response.data.confidence,
          severity: response.data.severity,
          timestamp: new Date()
        };
        setChatHistory(prev => [...prev, aiMessage]);
      } else {
        const errorMessage = {
          type: 'error',
          content: 'Failed to analyze message. Please try again.',
          timestamp: new Date()
        };
        setChatHistory(prev => [...prev, errorMessage]);
      }
    } catch (error) {
      const errorMessage = {
        type: 'error',
        content: 'Error connecting to server. Please try again.',
        timestamp: new Date()
      };
      setChatHistory(prev => [...prev, errorMessage]);
    }

    setMessage('');
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-primary-bg">
      {/* Header */}
      <div className="bg-primary-bg/95 backdrop-blur-sm border-b border-border-color">
        <div className="max-w-4xl mx-auto px-5 py-4 flex justify-between items-center">
          <button 
            onClick={onBack}
            className="flex items-center gap-2 text-text-secondary hover:text-accent-blue transition-colors"
          >
            ← Back to Home
          </button>
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 bg-accent-blue rounded-lg flex items-center justify-center text-primary-bg text-sm">
              🦅
            </div>
            <span className="font-orbitron text-xl font-bold text-accent-blue">HaWk</span>
          </div>
        </div>
      </div>

      {/* Chat Container */}
      <div className="max-w-4xl mx-auto px-5 py-10">
        <div className="chat-container">
          <div className="text-center mb-8">
            <h1 className="font-orbitron text-3xl font-bold text-text-primary mb-2">Threat Detection Chat</h1>
            <p className="text-text-secondary">Enter a message to analyze for potential threats</p>
          </div>

          {/* Chat History */}
          <div className="mb-6 max-h-96 overflow-y-auto space-y-4">
            {chatHistory.map((msg, index) => (
              <div key={index} className={`chat-message ${msg.type}`}>
                <div className="flex justify-between items-start mb-2">
                  <span className="font-semibold text-sm">
                    {msg.type === 'user' ? 'You' : msg.type === 'ai' ? 'AI Analysis' : 'System'}
                  </span>
                  <span className="text-xs text-text-muted">
                    {msg.timestamp.toLocaleTimeString()}
                  </span>
                </div>
                <p className="text-sm">{msg.content}</p>
                {msg.confidence && (
                  <div className="mt-2 text-xs">
                    <span className="text-text-muted">Confidence: </span>
                    <span className="text-accent-blue">{(msg.confidence * 100).toFixed(1)}%</span>
                    {msg.severity && (
                      <>
                        <span className="text-text-muted ml-4">Severity: </span>
                        <span className={`px-2 py-1 rounded text-xs font-semibold uppercase ${
                          msg.severity === 'High' ? 'bg-accent-red/20 text-accent-red' :
                          msg.severity === 'Medium' ? 'bg-yellow-500/20 text-yellow-500' :
                          msg.severity === 'Low' ? 'bg-accent-green/20 text-accent-green' :
                          'bg-text-muted/20 text-text-muted'
                        }`}>
                          {msg.severity}
                        </span>
                      </>
                    )}
                  </div>
                )}
              </div>
            ))}
            {loading && (
              <div className="chat-message ai">
                <div className="flex items-center gap-2">
                  <div className="spinner"></div>
                  <span className="text-sm">Analyzing message...</span>
                </div>
              </div>
            )}
          </div>

          {/* Message Input */}
          <form onSubmit={handleSubmit} className="flex gap-3">
            <input
              type="text"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Enter message to analyze..."
              className="flex-1 form-input"
              disabled={loading}
            />
            <button
              type="submit"
              disabled={loading || !message.trim()}
              className="px-6 py-3 bg-gradient-to-r from-accent-blue to-accent-green text-primary-bg font-semibold rounded-lg hover:shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Detect Threat
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}

// LoginSignup Component
function LoginSignup({ onBack, onLoginSuccess }) {
  const [isLogin, setIsLogin] = useState(true);
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    password: '',
    phone: ''
  });
  const [otp, setOtp] = useState('');
  const [showOtp, setShowOtp] = useState(false);
  const [userId, setUserId] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleInputChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      if (isLogin) {
        // Login
        const response = await axios.post(`${API_BASE_URL}/login`, {
          email: formData.email,
          password: formData.password
        });

        if (response.data.success) {
          localStorage.setItem('token', response.data.token);
          onLoginSuccess(response.data.user);
        } else {
          setError(response.data.message);
        }
      } else {
        // Register
        const response = await axios.post(`${API_BASE_URL}/register`, formData);

        if (response.data.success) {
          setUserId(response.data.user_id);
          setShowOtp(true);
          
          // For development: Get and display OTP
          try {
            const otpResponse = await axios.get(`${API_BASE_URL}/get-otp/${response.data.user_id}`);
            if (otpResponse.data.success) {
              console.log(`🔑 Your OTP for testing: ${otpResponse.data.otp}`);
              alert(`🔑 Your OTP for testing: ${otpResponse.data.otp}\n\n📱 If you didn't receive an SMS, check the backend console for the OTP.\n\n💡 To enable real SMS, set up Twilio credentials.`);
            }
          } catch (otpError) {
            console.log('Could not retrieve OTP for testing');
            alert('📱 Check the backend console for your OTP code.\n\n💡 If SMS is not working, the OTP will be displayed in the server console.');
          }
        } else {
          setError(response.data.message);
        }
      }
    } catch (error) {
      setError(error.response?.data?.message || 'An error occurred');
    }

    setLoading(false);
  };

  const handleOtpSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await axios.post(`${API_BASE_URL}/verify-otp`, {
        user_id: userId,
        otp: otp
      });

      if (response.data.success) {
        // OTP verified, now login
        const loginResponse = await axios.post(`${API_BASE_URL}/login`, {
          email: formData.email,
          password: formData.password
        });

        if (loginResponse.data.success) {
          localStorage.setItem('token', loginResponse.data.token);
          onLoginSuccess(loginResponse.data.user);
        }
      } else {
        setError(response.data.message);
      }
    } catch (error) {
      setError(error.response?.data?.message || 'An error occurred');
    }

    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-primary-bg flex items-center justify-center px-5">
      <div className="w-full max-w-md">
        {/* Header */}
        <div className="text-center mb-8">
          <button 
            onClick={onBack}
            className="flex items-center gap-2 text-text-secondary hover:text-accent-blue transition-colors mb-4"
          >
            ← Back to Home
          </button>
          <div className="flex items-center justify-center gap-3 mb-4">
            <div className="w-12 h-12 bg-accent-blue rounded-lg flex items-center justify-center text-primary-bg text-xl">
              🦅
            </div>
            <span className="font-orbitron text-2xl font-bold text-accent-blue">HaWk</span>
          </div>
          <h1 className="text-2xl font-bold text-text-primary">
            {showOtp ? 'Verify Phone Number' : isLogin ? 'Login' : 'Register'}
          </h1>
          <p className="text-text-secondary mt-2">
            {showOtp ? 'Enter the 6-digit code sent to your phone' : 
             isLogin ? 'Access your threat dashboard' : 'Join the response team'}
          </p>
        </div>

        {/* Form */}
        <div className="bg-card-bg rounded-2xl border border-border-color p-8">
          {error && (
            <div className="mb-4 p-3 bg-accent-red/20 border border-accent-red/50 rounded-lg text-accent-red text-sm">
              {error}
            </div>
          )}

          {showOtp ? (
            <form onSubmit={handleOtpSubmit}>
              <div className="mb-6">
                <label className="block text-sm font-medium text-text-primary mb-2">
                  Verification Code
                </label>
                <input
                  type="text"
                  value={otp}
                  onChange={(e) => setOtp(e.target.value)}
                  placeholder="Enter 6-digit code"
                  className="form-input w-full"
                  maxLength="6"
                  required
                />
              </div>
              <button
                type="submit"
                disabled={loading}
                className="w-full py-3 bg-gradient-to-r from-accent-blue to-accent-green text-primary-bg font-semibold rounded-lg hover:shadow-lg transition-all disabled:opacity-50"
              >
                {loading ? 'Verifying...' : 'Verify Code'}
              </button>
            </form>
          ) : (
            <form onSubmit={handleSubmit}>
              {!isLogin && (
                <div className="mb-4">
                  <label className="block text-sm font-medium text-text-primary mb-2">
                    Full Name
                  </label>
                  <input
                    type="text"
                    name="name"
                    value={formData.name}
                    onChange={handleInputChange}
                    className="form-input w-full"
                    required
                  />
                </div>
              )}

              <div className="mb-4">
                <label className="block text-sm font-medium text-text-primary mb-2">
                  Email
                </label>
                <input
                  type="email"
                  name="email"
                  value={formData.email}
                  onChange={handleInputChange}
                  className="form-input w-full"
                  required
                />
              </div>

              <div className="mb-4">
                <label className="block text-sm font-medium text-text-primary mb-2">
                  Password
                </label>
                <input
                  type="password"
                  name="password"
                  value={formData.password}
                  onChange={handleInputChange}
                  className="form-input w-full"
                  required
                />
              </div>

              {!isLogin && (
                <div className="mb-6">
                  <label className="block text-sm font-medium text-text-primary mb-2">
                    Phone Number
                  </label>
                  <input
                    type="tel"
                    name="phone"
                    value={formData.phone}
                    onChange={handleInputChange}
                    className="form-input w-full"
                    placeholder="+1234567890"
                    required
                  />
                </div>
              )}

              <button
                type="submit"
                disabled={loading}
                className="w-full py-3 bg-gradient-to-r from-accent-blue to-accent-green text-primary-bg font-semibold rounded-lg hover:shadow-lg transition-all disabled:opacity-50"
              >
                {loading ? (isLogin ? 'Logging in...' : 'Registering...') : (isLogin ? 'Login' : 'Register')}
              </button>
            </form>
          )}

          {!showOtp && (
            <div className="mt-6 text-center">
              <p className="text-text-secondary">
                {isLogin ? "Don't have an account? " : "Already have an account? "}
                <button
                  onClick={() => setIsLogin(!isLogin)}
                  className="text-accent-blue hover:underline"
                >
                  {isLogin ? 'Register' : 'Login'}
                </button>
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

// ThreatDashboard Component
function ThreatDashboard({ user, onLogout }) {
  const [threats, setThreats] = useState([]);
  const [loading, setLoading] = useState(true);
  const [alertPreferences, setAlertPreferences] = useState({
    sms_enabled: user?.sms_alerts_enabled || true,
    call_enabled: user?.call_alerts_enabled || true
  });

  useEffect(() => {
    fetchThreats();
    // Set up polling for real-time updates
    const interval = setInterval(fetchThreats, 30000); // Poll every 30 seconds
    return () => clearInterval(interval);
  }, []);

  const fetchThreats = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await axios.get(`${API_BASE_URL}/threats`, {
        headers: { Authorization: `Bearer ${token}` }
      });

      if (response.data.success) {
        setThreats(response.data.threats);
      }
    } catch (error) {
      console.error('Error fetching threats:', error);
    } finally {
      setLoading(false);
    }
  };

  const updateThreatStatus = async (threatId, newStatus) => {
    try {
      const token = localStorage.getItem('token');
      const response = await axios.put(`${API_BASE_URL}/threats/${threatId}/status`, {
        status: newStatus
      }, {
        headers: { Authorization: `Bearer ${token}` }
      });

      if (response.data.success) {
        setThreats(prev => prev.map(threat => 
          threat._id === threatId ? { ...threat, status: newStatus } : threat
        ));
      }
    } catch (error) {
      console.error('Error updating threat status:', error);
    }
  };

  const updateAlertPreferences = async (type, enabled) => {
    try {
      const token = localStorage.getItem('token');
      const newPreferences = {
        ...alertPreferences,
        [type]: enabled
      };

      const response = await axios.put(`${API_BASE_URL}/alerts/toggle`, newPreferences, {
        headers: { Authorization: `Bearer ${token}` }
      });

      if (response.data.success) {
        setAlertPreferences(newPreferences);
      }
    } catch (error) {
      console.error('Error updating alert preferences:', error);
    }
  };

  const getSeverityColor = (severity) => {
    switch (severity?.toLowerCase()) {
      case 'high': return 'severity-high';
      case 'medium': return 'severity-medium';
      case 'low': return 'severity-low';
      default: return 'severity-none';
    }
  };

  const getStatusColor = (status) => {
    switch (status?.toLowerCase()) {
      case 'new': return 'status-new';
      case 'investigating': return 'status-investigating';
      case 'resolved': return 'status-resolved';
      default: return 'status-new';
    }
  };

  return (
    <div className="min-h-screen bg-primary-bg">
      {/* Header */}
      <div className="bg-primary-bg/95 backdrop-blur-sm border-b border-border-color">
        <div className="max-w-7xl mx-auto px-5 py-4 flex justify-between items-center">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-accent-blue rounded-lg flex items-center justify-center text-primary-bg text-xl">
              🦅
            </div>
            <span className="font-orbitron text-2xl font-bold text-accent-blue">HaWk Dashboard</span>
          </div>
          <div className="flex items-center gap-4">
            <span className="text-text-secondary">Welcome, {user?.name}</span>
            <button
              onClick={onLogout}
              className="px-4 py-2 bg-transparent border border-accent-red text-accent-red rounded-lg hover:bg-accent-red/10 transition-all"
            >
              Logout
            </button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-5 py-8">
        {/* Alert Preferences */}
        <div className="bg-card-bg rounded-2xl border border-border-color p-6 mb-8">
          <h2 className="text-xl font-semibold text-text-primary mb-4">Alert Preferences</h2>
          <div className="flex gap-8">
            <div className="flex items-center gap-3">
              <span className="text-text-secondary">SMS Alerts</span>
              <label className="toggle-switch">
                <input
                  type="checkbox"
                  checked={alertPreferences.sms_enabled}
                  onChange={(e) => updateAlertPreferences('sms_enabled', e.target.checked)}
                />
                <span className="toggle-slider"></span>
              </label>
            </div>
            <div className="flex items-center gap-3">
              <span className="text-text-secondary">Call Alerts</span>
              <label className="toggle-switch">
                <input
                  type="checkbox"
                  checked={alertPreferences.call_enabled}
                  onChange={(e) => updateAlertPreferences('call_enabled', e.target.checked)}
                />
                <span className="toggle-slider"></span>
              </label>
            </div>
          </div>
        </div>

        {/* Threats Table */}
        <div className="bg-card-bg rounded-2xl border border-border-color overflow-hidden">
          <div className="bg-secondary-bg px-6 py-4 border-b border-border-color">
            <h2 className="text-xl font-semibold text-text-primary">Threat Reports</h2>
            <p className="text-text-secondary text-sm mt-1">
              {threats.length} total threats detected
            </p>
          </div>

          {loading ? (
            <div className="p-8 text-center">
              <div className="spinner mx-auto mb-4"></div>
              <p className="text-text-secondary">Loading threats...</p>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="threat-table">
                <thead>
                  <tr>
                    <th>Date/Time</th>
                    <th>Source</th>
                    <th>Location</th>
                    <th>Message</th>
                    <th>Severity</th>
                    <th>AI Prediction</th>
                    <th>Status</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {threats.map((threat) => (
                    <tr key={threat._id}>
                      <td>
                        <div className="text-sm">
                          <div className="font-medium">{threat.date}</div>
                          <div className="text-text-muted">{threat.time}</div>
                        </div>
                      </td>
                      <td>
                        <span className="px-2 py-1 bg-accent-blue/20 text-accent-blue rounded text-xs font-semibold">
                          {threat.source}
                        </span>
                      </td>
                      <td className="text-text-secondary">
                        {threat.city || 'Unknown'}
                      </td>
                      <td className="max-w-xs">
                        <div className="text-sm text-text-secondary truncate" title={threat.message}>
                          {threat.message}
                        </div>
                      </td>
                      <td>
                        <span className={`status-badge ${getSeverityColor(threat.severity)}`}>
                          {threat.severity || 'Unknown'}
                        </span>
                      </td>
                      <td>
                        {threat.ai_prediction ? (
                          <div className="text-sm">
                            <div className="font-medium">{threat.ai_prediction.prediction}</div>
                            <div className="text-text-muted">
                              {(threat.ai_prediction.confidence * 100).toFixed(1)}% confidence
                            </div>
                          </div>
                        ) : (
                          <span className="text-text-muted text-sm">Processing...</span>
                        )}
                      </td>
                      <td>
                        <span className={`status-badge ${getStatusColor(threat.status)}`}>
                          {threat.status}
                        </span>
                      </td>
                      <td>
                        <select
                          value={threat.status}
                          onChange={(e) => updateThreatStatus(threat._id, e.target.value)}
                          className="bg-secondary-bg border border-border-color rounded px-2 py-1 text-sm text-text-primary"
                        >
                          <option value="New">New</option>
                          <option value="Investigating">Investigating</option>
                          <option value="Resolved">Resolved</option>
                        </select>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
