"""
Test Runner Script.
Runs all unit and integration tests across the project.
Usage: python run_tests.py
"""

import unittest
import sys

def main():
    print("=======================================================")
    print(" Running Multimodal Attendance & Engagement Agent Tests")
    print("=======================================================\n")

    loader = unittest.TestLoader()
    suite = loader.discover("tests", pattern="test_*.py")
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    if result.wasSuccessful():
        print("\n[SUCCESS] All unit & integration tests passed!")
        sys.exit(0)
    else:
        print("\n[FAILURE] Some tests failed.")
        sys.exit(1)

if __name__ == "__main__":
    main()
