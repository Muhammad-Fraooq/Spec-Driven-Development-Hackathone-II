#!/usr/bin/env python3
"""
Debug script to run the server and see errors
"""
import sys
import os
import traceback

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    print("Attempting to import main app...")
    from src.main import app
    print("Successfully imported app")
    
    import uvicorn
    print("Starting server...")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="debug")
    
except ImportError as e:
    print(f"Import error: {e}")
    traceback.print_exc()
    sys.exit(1)
except Exception as e:
    print(f"General error: {e}")
    traceback.print_exc()
    sys.exit(1)