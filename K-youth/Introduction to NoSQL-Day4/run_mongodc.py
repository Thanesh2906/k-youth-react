#!/usr/bin/env python3
"""
MongoDB CRUD API Entry Point

This script provides a proper entry point to run the MongoDB CRUD API.
Run this script from the project root directory.
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mongodc.main import main

if __name__ == "__main__":
    main() 