# YouTube to MP3 Converter - Usage Tips

## Quick Start

```bash
# Single video
python youtube_to_mp3.py 'https://www.youtube.com/watch?v=VIDEO_ID'

# Playlist
python youtube_to_mp3.py 'https://www.youtube.com/playlist?list=PLAYLIST_ID'

# Custom output folder
python youtube_to_mp3.py 'URL' -o music_folder
```

## Important: URL Format

**CRITICAL:** When pasting YouTube URLs, ensure there are NO backslashes (`\`) in the URL.

❌ **Wrong:**
```bash
python youtube_to_mp3.py 'https://www.youtube.com/playlist\?list\=PLek2x5FM1gfudqVJkeo2G0wVz99XTSuIH'
```

✅ **Correct:**
```bash
python youtube_to_mp3.py 'https://www.youtube.com/playlist?list=PLek2x5FM1gfudqVJkeo2G0wVz99XTSuIH'
```

### Why This Happens
Some shells or copy-paste operations may add backslashes to escape special characters. Always:
- Use single quotes `'...'` around the URL
- Verify the URL has no `\` characters before `?` or `=`
- Copy the URL directly from your browser's address bar

## How It Works

The script will:
1. Detect if the URL is a single video or playlist
2. Skip unavailable videos automatically (deleted, private, or account terminated)
3. Download available videos and convert them to MP3 (192 kbps)
4. Save files to the `downloads` folder (or your custom folder)

## Common Warnings (Safe to Ignore)

### "No supported JavaScript runtime" Warning
- The script still works fine without it
- Using android and web clients as fallback

### "PO Token" Warnings
- Not critical - videos still download successfully
- The script uses web client which doesn't require tokens
- Only needed for certain restricted formats

### "X unavailable videos are hidden"
- Normal for playlists with old or removed videos
- Script automatically skips these and continues

## Troubleshooting

### No videos download from playlist
- Check if the playlist is public
- Many old playlists have deleted/unavailable videos
- Try downloading a single video first to test

### Downloads are slow
- This is normal for playlists
- Speed depends on your internet connection
- Large playlists can take considerable time

### "Video is not available" errors
- The video has been deleted, made private, or the account was terminated
- Script will skip it and continue with next video
- No action needed on your part

## Output Files

Files are saved as:
- Format: MP3 (192 kbps)
- Filename: Original video title + `.mp3`
- Location: `downloads/` folder (or custom folder you specified)

## Example Session

```bash
$ python youtube_to_mp3.py 'https://www.youtube.com/playlist?list=PLAYLIST_ID'
============================================================
YouTube to MP3 Converter
============================================================

Processing: https://www.youtube.com/playlist?list=PLAYLIST_ID

Found playlist: My Favorite Songs
Number of videos: 25

Starting download...

[download] Downloading item 1 of 25
... (progress continues)

✓ Download complete!
Files saved to: /Users/I505947/youtube/downloads
```
