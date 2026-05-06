#!/usr/bin/env python3
"""
YouTube to MP3 Converter
Supports both single videos and playlists
"""

import os
import sys
import argparse
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp is not installed.")
    print("Install it with: pip install yt-dlp")
    sys.exit(1)


def download_audio(url, output_dir="downloads"):
    """
    Download audio from YouTube video or playlist and convert to MP3

    Args:
        url: YouTube video or playlist URL
        output_dir: Directory to save downloaded files
    """
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Configure yt-dlp options
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'quiet': False,
        'no_warnings': False,
        'extract_flat': False,
        'ignoreerrors': True,  # Skip unavailable videos in playlists
        'continuedl': True,  # Resume downloads
        'extractor_args': {'youtube': {'player_client': ['android', 'web']}},  # Use multiple clients
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\nProcessing: {url}")
            info = ydl.extract_info(url, download=False)

            # Check if it's a playlist
            if 'entries' in info:
                print(f"\nFound playlist: {info.get('title', 'Unknown')}")
                print(f"Number of videos: {len(info['entries'])}")
                print("\nStarting download...\n")
            else:
                print(f"\nFound video: {info.get('title', 'Unknown')}")
                print("\nStarting download...\n")

            # Download and convert
            ydl.download([url])
            print("\n✓ Download complete!")
            print(f"Files saved to: {os.path.abspath(output_dir)}")

    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Download YouTube videos/playlists and convert to MP3',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "https://www.youtube.com/watch?v=VIDEO_ID"
  %(prog)s "https://www.youtube.com/playlist?list=PLAYLIST_ID"
  %(prog)s "https://www.youtube.com/watch?v=VIDEO_ID" -o my_music
        """
    )

    parser.add_argument(
        'url',
        help='YouTube video or playlist URL'
    )

    parser.add_argument(
        '-o', '--output',
        default='downloads',
        help='Output directory (default: downloads)'
    )

    args = parser.parse_args()

    print("=" * 60)
    print("YouTube to MP3 Converter")
    print("=" * 60)

    download_audio(args.url, args.output)


if __name__ == "__main__":
    main()
