"""
Shared helper functions for HTML Email Obfuscation Detector
"""
def load_email(path):
    """Loads HTML email content from a file."""
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()
