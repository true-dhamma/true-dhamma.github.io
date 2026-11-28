#!/usr/bin/env python3
"""Wrapper: semicolon count vs baseline. See check_punctuation.py for rules."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_punctuation as cp

if __name__ == "__main__":
    # Force the punctuation script; pass through args.
    sys.exit(cp.main())
