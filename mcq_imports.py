#!/usr/bin/env python3
"""
Script to import all content from mcq.ipynb notebook with proper imports
"""

# First cell imports
import os
import json
import pandas as pd
import traceback

print("✓ Basic imports successful:")
print("  - os")
print("  - json") 
print("  - pandas")
print("  - traceback")

# Second cell import (fixed)
try:
    # Try the newer langchain structure first
    from langchain_openai import ChatOpenAI
    print("✓ Successfully imported ChatOpenAI from langchain_openai")
except ImportError:
    try:
        # Try the older langchain structure
        from langchain.chat_models import ChatOpenAI
        print("✓ Successfully imported ChatOpenAI from langchain.chat_models")
    except ImportError:
        try:
            # Try another common import pattern
            from langchain.llms import OpenAI as ChatOpenAI
            print("✓ Successfully imported OpenAI as ChatOpenAI from langchain.llms")
        except ImportError:
            print("❌ Failed to import ChatOpenAI - langchain may not be installed or configured properly")
            print("   You may need to install: pip install langchain-openai")

print("\n" + "="*50)
print("All imports from mcq.ipynb have been processed!")
print("="*50)