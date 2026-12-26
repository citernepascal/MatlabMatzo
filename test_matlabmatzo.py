# test_matlabmatzo.py
"""
Tests for MatlabMatzo module.
"""

import unittest
from matlabmatzo import MatlabMatzo

class TestMatlabMatzo(unittest.TestCase):
    """Test cases for MatlabMatzo class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MatlabMatzo()
        self.assertIsInstance(instance, MatlabMatzo)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MatlabMatzo()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
