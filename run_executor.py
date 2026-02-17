#!/usr/bin/env python3
import sys
import os

# Add the current directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from python.helpers import openclaw_bridge

if __name__ == "__main__":
    openclaw_bridge.main()
