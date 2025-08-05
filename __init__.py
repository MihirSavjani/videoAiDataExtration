"""
Video Analysis and Report Generator

A Python application that analyzes video files using Google Gemini 1.5 Pro API
and generates comprehensive Microsoft Word (.docx) reports with scene-by-scene breakdowns.

This package provides:
- Scene detection using pyscenedetect
- AI-powered video analysis using Google Gemini
- Professional DOCX report generation
- Command-line interface for easy usage

Author: AI Assistant
Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "AI Assistant"
__description__ = "Video Analysis and Report Generator using Google Gemini AI"

# Import main functions for easy access
from .video_processor import detect_scenes
from .analyzer import analyze_video
from .documenter import create_report

__all__ = [
    'detect_scenes',
    'analyze_video', 
    'create_report'
] 