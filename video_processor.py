from scenedetect import detect, ContentDetector
import cv2


def detect_scenes(video_path: str) -> list:
    """
    Detect scenes in a video file using scenedetect library.
    
    Args:
        video_path (str): Path to the video file
        
    Returns:
        list: List of tuples containing (start_time, end_time) as strings
    """
    try:
        # Use the modern detect function
        scene_list = detect(video_path, ContentDetector(threshold=27))
        
        # Convert scene list to required format
        scenes = []
        for i, scene in enumerate(scene_list):
            start_time = scene[0].get_seconds()
            end_time = scene[1].get_seconds() if scene[1] else None
            
            # If end_time is None, we need to get the video duration
            if end_time is None:
                cap = cv2.VideoCapture(video_path)
                fps = cap.get(cv2.CAP_PROP_FPS)
                frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                duration = frame_count / fps
                cap.release()
                end_time = duration
            
            # Convert seconds to HH:MM:SS.mmm format
            start_str = format_timecode(start_time)
            end_str = format_timecode(end_time)
            
            scenes.append((start_str, end_str))
        
        return scenes
        
    except Exception as e:
        print(f"Error detecting scenes: {e}")
        return []


def format_timecode(seconds: float) -> str:
    """
    Convert seconds to HH:MM:SS.mmm format.
    
    Args:
        seconds (float): Time in seconds
        
    Returns:
        str: Formatted timecode
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    milliseconds = int((seconds % 1) * 1000)
    
    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{milliseconds:03d}" 