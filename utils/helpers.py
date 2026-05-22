# utils/helpers.py

import re
import os
from datetime import datetime


EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"


def extract_emails_from_text(text: str) -> set:
    """Extract emails using regex"""
    if not text:
        return set()
    return set(re.findall(EMAIL_REGEX, text))


def ensure_folder(path: str):
    """Create folder if not exists"""
    os.makedirs(path, exist_ok=True)


def log_message(log_file: str, message: str):
    """Simple logger"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")