"""
Automated tests for HTML Email Obfuscation Detector
"""
import unittest
from detector.obfuscation_detector import detect_obfuscation
from utils.helpers import load_email

class TestObfuscationDetection(unittest.TestCase):
    def test_hidden_elements(self):
        html = '<div style="display:none">Hidden</div>'
        result = detect_obfuscation(html)
        self.assertGreaterEqual(result['hidden_elements_count'], 1)

if __name__ == "__main__":
    unittest.main()
