#!/usr/bin/env python3
"""
Test script to verify that all dependencies are properly installed
and the modules can be imported successfully.
"""

import sys
import os

def test_imports():
    """Test importing all required modules."""
    print("Testing module imports...")
    
    try:
        import google.generativeai as genai
        print("✓ google-generativeai imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import google-generativeai: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✓ python-dotenv imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import python-dotenv: {e}")
        return False
    
    try:
        from docx import Document
        print("✓ python-docx imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import python-docx: {e}")
        return False
    
    try:
        from scenedetect import SceneManager, ContentDetector
        print("✓ pyscenedetect imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import pyscenedetect: {e}")
        return False
    
    try:
        import cv2
        print("✓ opencv-python imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import opencv-python: {e}")
        return False
    
    return True

def test_project_modules():
    """Test importing project-specific modules."""
    print("\nTesting project module imports...")
    
    try:
        from video_processor import detect_scenes
        print("✓ video_processor module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import video_processor: {e}")
        return False
    
    try:
        from analyzer import analyze_video
        print("✓ analyzer module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import analyzer: {e}")
        return False
    
    try:
        from documenter import create_report
        print("✓ documenter module imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import documenter: {e}")
        return False
    
    return True

def test_environment():
    """Test environment setup."""
    print("\nTesting environment setup...")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        print("✓ .env file found")
    else:
        print("✗ .env file not found")
        return False
    
    # Check if directories exist
    if os.path.exists('videos'):
        print("✓ videos directory exists")
    else:
        print("✗ videos directory not found")
        return False
    
    if os.path.exists('reports'):
        print("✓ reports directory exists")
    else:
        print("✗ reports directory not found")
        return False
    
    return True

def main():
    """Run all tests."""
    print("Video Analysis and Report Generator - Installation Test")
    print("=" * 55)
    
    all_passed = True
    
    # Test imports
    if not test_imports():
        all_passed = False
    
    # Test project modules
    if not test_project_modules():
        all_passed = False
    
    # Test environment
    if not test_environment():
        all_passed = False
    
    print("\n" + "=" * 55)
    if all_passed:
        print("✓ All tests passed! The installation is ready.")
        print("\nNext steps:")
        print("1. Update the .env file with your Google AI API key")
        print("2. Place a video file in the videos/ directory")
        print("3. Run: python main.py videos/your_video.mp4")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        print("\nTo fix installation issues:")
        print("1. Run: pip install -r requirements.txt")
        print("2. Make sure all files are in the correct locations")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 