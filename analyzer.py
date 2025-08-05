import os
import json
import time
import google.generativeai as genai
from dotenv import load_dotenv


def analyze_video(video_path: str, scenes: list) -> dict:
    """
    Analyze video using Google Gemini 1.5 Pro API.
    
    Args:
        video_path (str): Path to the video file
        scenes (list): List of scene tuples with start/end times
        
    Returns:
        dict: Analysis results as a dictionary
    """
    try:
        # Load environment variables
        load_dotenv()
        
        # Configure Gemini API
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        
        # Upload video file with retry logic
        print("Uploading video to Gemini...")
        uploaded_file = None
        max_retries = 3
        
        for attempt in range(max_retries):
            try:
                uploaded_file = genai.upload_file(video_path)
                print(f"File uploaded successfully: {uploaded_file.name}")
                
                # Wait a moment for the file to become active
                time.sleep(2)
                
                # Verify file is active
                file_info = genai.get_file(uploaded_file.name)
                if file_info.state == 'ACTIVE':
                    print("File is active and ready for analysis")
                    break
                else:
                    print(f"File state: {file_info.state}, waiting...")
                    time.sleep(5)
                    
            except Exception as e:
                print(f"Upload attempt {attempt + 1} failed: {e}")
                if attempt < max_retries - 1:
                    print("Retrying upload...")
                    time.sleep(3)
                else:
                    raise Exception(f"Failed to upload file after {max_retries} attempts: {e}")
        
        if not uploaded_file:
            raise Exception("Failed to upload video file")
        
        # Define model with better audio transcription capabilities
        model = genai.GenerativeModel('gemini-1.5-pro-latest')
        
        # Configure safety settings to allow transcription
        safety_settings = [
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH", 
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_NONE"
            }
        ]
        
        # Create scene-specific transcript instructions
        scene_instructions = ""
        for i, scene in enumerate(scenes):
            start_time, end_time = scene
            scene_instructions += f"\nScene {i+1} ({start_time} - {end_time}): Transcribe ONLY the speech from {start_time} to {end_time}. "
        
        # Create detailed prompt with emphasis on transcript extraction
        prompt_template = f"""
You are an expert video analyst and audio transcription specialist. Your primary task is to LISTEN CAREFULLY to the audio content and provide accurate transcriptions for EACH SCENE SEPARATELY.

The video has been segmented into the following scenes based on timestamps: {scenes}

CRITICAL: This video contains spoken explanations and narration. You MUST listen to the audio and transcribe ONLY the words spoken within each specific scene's time range.

Your JSON output must follow this exact structure:
{{
"video_title": "A concise, descriptive title for the video content.",
"executive_summary": "A 3-4 sentence summary of the entire video's purpose and key takeaways.",
"scene_analysis": [
{{
"scene_number": 1,
"timestamp": "START_TIMECODE - END_TIMECODE",
"visual_description": "Describe the setting, key objects, and overall visual mood of this scene.",
"actions_and_events": "Detail the specific actions and events that occur in this scene.",
"spoken_transcript": "TRANSCRIBE ONLY THE WORDS SPOKEN DURING THIS SPECIFIC SCENE'S TIME RANGE. Listen to the audio from START_TIMECODE to END_TIMECODE and write down exactly what is being said during that time period only."
}}
]
}}

SCENE-BY-SCENE TRANSCRIPTION INSTRUCTIONS:
{scene_instructions}

CRITICAL RULES:
1. Each scene has its own time range - transcribe ONLY the speech within that time range
2. Do NOT put the entire video transcript in Scene 1
3. Do NOT leave any scene transcript empty
4. Each scene should have its own unique transcript based on its time range
5. Listen carefully to the audio timing and match transcripts to the correct scenes
6. If a scene has no speech, write "No speech detected in this scene"

IMPORTANT: This is an educational/instructional video with spoken content. Please listen carefully and transcribe each scene's speech separately.
"""
        
        # Generate content with retry logic
        print("Analyzing video with Gemini...")
        response = None
        
        for attempt in range(max_retries):
            try:
                response = model.generate_content(
                    [prompt_template, uploaded_file],
                    safety_settings=safety_settings,
                    generation_config={
                        "temperature": 0.1,  # Lower temperature for more accurate transcription
                        "top_p": 0.8,
                        "top_k": 40
                    }
                )
                break
            except Exception as e:
                print(f"Analysis attempt {attempt + 1} failed: {e}")
                if attempt < max_retries - 1:
                    print("Retrying analysis...")
                    time.sleep(3)
                else:
                    raise Exception(f"Failed to analyze video after {max_retries} attempts: {e}")
        
        if not response:
            raise Exception("Failed to generate analysis")
        
        # Clean response text
        response_text = response.text.strip()
        
        # Debug: Print the response structure
        print("DEBUG: Response structure:")
        print(response_text[:500] + "..." if len(response_text) > 500 else response_text)
        
        # Extract JSON from markdown response
        json_start = response_text.find('{')
        json_end = response_text.rfind('}') + 1
        
        if json_start == -1 or json_end == 0:
            raise Exception("No valid JSON found in response")
        
        # Extract only the JSON part
        json_text = response_text[json_start:json_end]
        print("DEBUG: Extracted JSON:")
        print(json_text[:300] + "..." if len(json_text) > 300 else json_text)
        
        # Parse JSON
        try:
            analysis_data = json.loads(json_text)
            
            # Debug: Check transcript fields
            print("DEBUG: Checking transcript fields...")
            scene_analysis = analysis_data.get('scene_analysis', [])
            for i, scene in enumerate(scene_analysis):
                transcript = scene.get('spoken_transcript', '')
                print(f"Scene {i+1} transcript length: {len(transcript)}")
                print(f"Scene {i+1} transcript preview: {transcript[:100]}...")
            
            # Clean up uploaded file
            try:
                genai.delete_file(uploaded_file.name)
                print("Uploaded file cleaned up successfully")
            except Exception as e:
                print(f"Warning: Could not clean up uploaded file: {e}")
            
            return analysis_data
            
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON response: {e}")
            print(f"JSON text: {json_text}")
            raise
            
    except Exception as e:
        print(f"Error analyzing video: {e}")
        raise 