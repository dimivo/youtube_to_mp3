# YouTube to MP3 Converter

A Python script to download YouTube videos and playlists, converting them to MP3 format.

## Features

- Download single YouTube videos as MP3
- Download entire playlists as MP3
- High-quality audio (192 kbps)
- Custom output directory support
- Progress display during download

## Requirements

- Python 3.6+
- yt-dlp
- ffmpeg (for audio conversion)

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Install ffmpeg:
   - **Mac**: `brew install ffmpeg`
   - **Ubuntu/Debian**: `sudo apt install ffmpeg`
   - **Windows**: Download from https://ffmpeg.org/download.html

## Usage

### Single Video
```bash
python youtube_to_mp3.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Playlist
```bash
python youtube_to_mp3.py "https://www.youtube.com/playlist?list=PLAYLIST_ID"
```

### Custom Output Directory
```bash
python youtube_to_mp3.py "URL" -o my_music_folder
```

### Help
```bash
python youtube_to_mp3.py --help
```

## Output

Downloaded MP3 files are saved to the `downloads` folder (or custom directory) with the video title as filename.

## Notes

- Make sure you have permission to download the content
- Large playlists may take time to process
- Internet connection speed affects download time
