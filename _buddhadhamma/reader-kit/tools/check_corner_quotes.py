#!/usr/bin/env python3
"""Wrapper: fail if 「」 appear in the 43 book MD files. See check_punctuation.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_punctuation as cp

if __name__ == "__main__":
    sys.exit(cp.main())
