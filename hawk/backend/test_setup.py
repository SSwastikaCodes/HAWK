#!/usr/bin/env python3
"""
Simple test script to verify HaWk backend setup
"""

import sys
import os
import importlib.util

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing module imports...")
    
    required_modules = [
        'flask',
        'flask_cors',
        'pymongo',
        'jwt',
        'tensorflow',
        'pandas',
        'numpy',
        'requests'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            if module == 'jwt':
                import jwt
            else:
                __import__(module)
            print(f"  ✅ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        print("Please install missing dependencies with: pip install -r requirements.txt")
        return False
    
    print("✅ All required modules imported successfully")
    return True

def test_config():
    """Test configuration loading"""
    print("\n🔧 Testing configuration...")
    
    try:
        import config
        print("  ✅ config.py loaded successfully")
        
        # Test key configuration values
        if hasattr(config.Config, 'SECRET_KEY'):
            print("  ✅ SECRET_KEY configured")
        if hasattr(config.Config, 'MONGODB_URI'):
            print("  ✅ MONGODB_URI configured")
        if hasattr(config.Config, 'MODEL_PATH'):
            print("  ✅ MODEL_PATH configured")
        
        return True
    except Exception as e:
        print(f"  ❌ Configuration error: {e}")
        return False

def test_ai_model():
    """Test AI model availability"""
    print("\n🤖 Testing AI model...")
    
    try:
        import config
        
        # Check if model files exist
        model_path = config.Config.MODEL_PATH
        tokenizer_path = config.Config.TOKENIZER_PATH
        
        if os.path.exists(model_path):
            print(f"  ✅ Model file found: {model_path}")
        else:
            print(f"  ⚠️  Model file not found: {model_path}")
            print("     The system will use keyword-based detection as fallback")
        
        if os.path.exists(tokenizer_path):
            print(f"  ✅ Tokenizer file found: {tokenizer_path}")
        else:
            print(f"  ⚠️  Tokenizer file not found: {tokenizer_path}")
            print("     The system will use keyword-based detection as fallback")
        
        return True
    except Exception as e:
        print(f"  ❌ AI model test error: {e}")
        return False

def test_database_connection():
    """Test MongoDB connection"""
    print("\n📊 Testing database connection...")
    
    try:
        from pymongo import MongoClient
        import config
        
        client = MongoClient(config.Config.MONGODB_URI, serverSelectionTimeoutMS=5000)
        client.server_info()  # This will raise an exception if connection fails
        print("  ✅ MongoDB connection successful")
        
        # Test database access
        db = client[config.Config.MONGODB_DB]
        collections = db.list_collection_names()
        print(f"  ✅ Database access successful. Collections: {collections}")
        
        client.close()
        return True
    except Exception as e:
        print(f"  ❌ Database connection failed: {e}")
        print("     Please ensure MongoDB is running and accessible")
        return False

def test_flask_app():
    """Test Flask app creation"""
    print("\n🌐 Testing Flask app...")
    
    try:
        from app import app
        print("  ✅ Flask app created successfully")
        
        # Test if app has required routes
        routes = [rule.rule for rule in app.url_map.iter_rules()]
        required_routes = [
            '/api/register',
            '/api/login',
            '/api/predict-manual',
            '/api/threats'
        ]
        
        missing_routes = []
        for route in required_routes:
            if route not in routes:
                missing_routes.append(route)
        
        if missing_routes:
            print(f"  ⚠️  Missing routes: {missing_routes}")
        else:
            print("  ✅ All required API routes found")
        
        return True
    except Exception as e:
        print(f"  ❌ Flask app test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🦅 HaWk Backend Setup Test")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_config,
        test_ai_model,
        test_database_connection,
        test_flask_app
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"  ❌ Test failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! HaWk backend is ready to run.")
        print("   Start the server with: python app.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues before running HaWk.")
        print("   Check the error messages above for details.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
