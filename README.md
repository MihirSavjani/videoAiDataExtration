# Video Analysis and Report Generator

This Python application automates the process of analyzing video files using Google Gemini 1.5 Pro API and generates comprehensive Microsoft Word (`.docx`) reports summarizing the video's content scene by scene.

## Features

- **Automatic Scene Detection**: Uses `pyscenedetect` to identify scene breaks in videos
- **AI-Powered Analysis**: Leverages Google Gemini 1.5 Pro for comprehensive visual and audio analysis
- **Structured Reports**: Generates well-formatted DOCX reports with scene-by-scene breakdowns
- **Command-Line Interface**: Easy-to-use CLI for processing videos

## Project Structure

```
video-to-report/
├── main.py                 # Main script to run the application
├── analyzer.py             # Handles all interaction with the Gemini API
├── documenter.py           # Handles the creation of the DOCX report
├── video_processor.py      # Handles scene detection
├── requirements.txt        # Lists all Python dependencies
├── .env                    # Stores the API key securely
├── videos/                 # Folder for input video files
├── reports/                # Folder for output DOCX files
└── README.md              # This file
```

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your Google AI API key**:
   - Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Edit the `.env` file and replace `YOUR_API_KEY_HERE` with your actual API key:
     ```
     GOOGLE_API_KEY="your_actual_api_key_here"
     ```

## Usage

### Basic Usage

```bash
python main.py path/to/your/video.mp4
```

### Example

```bash
python main.py videos/sample_video.mp4
```

This will:
1. Detect scenes in the video
2. Upload the video to Gemini AI for analysis
3. Generate a comprehensive DOCX report in the `reports/` folder

### Output

The application generates a DOCX report containing:
- **Video Title**: Descriptive title for the video content
- **Executive Summary**: 3-4 sentence overview of the video's purpose and key takeaways
- **Scene-by-Scene Analysis**: For each detected scene:
  - **Visuals**: Description of setting, objects, and visual mood
  - **Events**: Specific actions and events that occur
  - **Transcript**: Accurate transcript of spoken words

## Requirements

- Python 3.7+
- Google AI API key
- Supported video formats: MP4, AVI, MOV, etc.

## Dependencies

- `google-generativeai`: Google Gemini API client
- `python-dotenv`: Environment variable management
- `python-docx`: Microsoft Word document creation
- `pyscenedetect[opencv]`: Video scene detection
- `moviepy`: Video processing utilities

## Error Handling

The application includes comprehensive error handling for:
- Missing video files
- Invalid API keys
- Network connectivity issues
- Video format compatibility
- JSON parsing errors

## Security Notes

- **Never commit your `.env` file** to version control
- Keep your API key secure and don't share it publicly
- The application automatically cleans up uploaded files after analysis

## Troubleshooting

### Common Issues

1. **"GOOGLE_API_KEY not found"**: Make sure your `.env` file exists and contains the correct API key
2. **"Video file not found"**: Check that the video path is correct and the file exists
3. **"No scenes detected"**: Try with a different video or check if the video has clear scene transitions
4. **API errors**: Verify your API key is valid and you have sufficient quota

### Performance Tips

- Larger videos will take longer to process
- Scene detection can be adjusted by modifying the threshold in `video_processor.py`
- The application processes videos in chunks to manage memory usage

## License

This project is provided as-is for educational and personal use. 