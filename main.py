#!/usr/bin/env python3
"""Source file for the API bill apology message."""
from source import ENTRY_MSG
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY_MSG)