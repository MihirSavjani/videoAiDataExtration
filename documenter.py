from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH


def create_report(analysis_data: dict, output_path: str):
    """
    Create a DOCX report from the analysis data.
    
    Args:
        analysis_data (dict): Analysis data from Gemini API
        output_path (str): Path where to save the DOCX file
    """
    try:
        # Create new document
        doc = Document()
        
        # Add video title as main heading
        title = doc.add_heading(analysis_data.get('video_title', 'Video Analysis Report'), 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Add executive summary
        doc.add_heading('Executive Summary', level=1)
        doc.add_paragraph(analysis_data.get('executive_summary', 'No executive summary available.'))
        
        # Add scene analysis
        scene_analysis = analysis_data.get('scene_analysis', [])
        
        for scene in scene_analysis:
            scene_number = scene.get('scene_number', 'Unknown')
            timestamp = scene.get('timestamp', 'Unknown')
            
            # Add scene title
            scene_title = f"Scene {scene_number}: {timestamp}"
            doc.add_heading(scene_title, level=1)
            
            # Add visual description
            doc.add_heading('Visuals:', level=2)
            doc.add_paragraph(scene.get('visual_description', 'No visual description available.'))
            
            # Add actions and events
            doc.add_heading('Events:', level=2)
            doc.add_paragraph(scene.get('actions_and_events', 'No events description available.'))
            
            # Add transcript
            doc.add_heading('Transcript:', level=2)
            doc.add_paragraph(scene.get('spoken_transcript', 'No transcript available.'))
            
            # Add spacing between scenes
            doc.add_paragraph()
        
        # Save document
        doc.save(output_path)
        print(f"Report saved to: {output_path}")
        
    except Exception as e:
        print(f"Error creating report: {e}")
        raise 