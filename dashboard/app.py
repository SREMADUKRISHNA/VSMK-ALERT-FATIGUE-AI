import uvicorn
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from api.main import app, config

if __name__ == "__main__":
    # Force port 5000 and localhost as per requirements
    uvicorn.run("api.main:app", host="127.0.0.1", port=5000, reload=True)
