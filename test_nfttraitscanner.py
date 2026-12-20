# test_nfttraitscanner.py
"""
Tests for nfttraitscanner module.
"""

import unittest
from nfttraitscanner import nfttraitscanner

class Testnfttraitscanner(unittest.TestCase):
    """Test cases for nfttraitscanner class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = nfttraitscanner()
        self.assertIsInstance(instance, nfttraitscanner)
        
    def test_run_method(self):
        """Test the run method."""
        instance = nfttraitscanner()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
