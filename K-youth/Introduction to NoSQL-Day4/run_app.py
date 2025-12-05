#!/usr/bin/env python3
"""
Run script for MongoDB CRUD API

This script properly sets up the Python path and runs the FastAPI application.
"""

import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Now import and run the application
if __name__ == "__main__":
    from mongodc.main import main
    main() 