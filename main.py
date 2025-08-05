import os
import argparse
from video_processor import detect_scenes
from analyzer import analyze_video
from documenter import create_report


def main():
    """Main application function."""
    # Set up argument parser
    parser = argparse.ArgumentParser(
        description='Analyze a video file and generate a comprehensive DOCX report using Google Gemini AI.'
    )
    parser.add_argument(
        'video_path',
        help='Path to the video file to analyze'
    )
    
    # Parse arguments
    args = parser.parse_args()
    video_path = args.video_path
    
    try:
        # Check if input video file exists
        if not os.path.exists(video_path):
            print(f"Error: Video file '{video_path}' not found.")
            return
        
        print(f"Starting analysis of video: {video_path}")
        
        # Step 1: Detect scenes
        print("Step 1: Detecting scenes...")
        scenes = detect_scenes(video_path)
        
        if not scenes:
            print("Error: No scenes detected in the video.")
            return
        
        print(f"Scene detection complete. Found {len(scenes)} scenes.")
        
        # Step 2: Analyze video with Gemini
        print("Step 2: Analyzing video with Gemini AI...")
        analysis_data = analyze_video(video_path, scenes)
        
        if not analysis_data:
            print("Error: Failed to analyze video.")
            return
        
        print("Analysis complete.")
        
        # Step 3: Generate report
        print("Step 3: Generating DOCX report...")
        
        # Create output filename
        video_name = os.path.splitext(os.path.basename(video_path))[0]
        output_path = os.path.join('reports', f"{video_name}_report.docx")
        
        # Ensure reports directory exists
        os.makedirs('reports', exist_ok=True)
        
        # Create the report
        create_report(analysis_data, output_path)
        
        print(f"Report generated successfully at: {output_path}")
        print("Analysis complete!")
        
    except Exception as e:
        print(f"Error during analysis: {e}")
        return


if __name__ == "__main__":
    main() 