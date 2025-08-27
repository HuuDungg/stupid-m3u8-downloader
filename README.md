# Rophim Downloader

A Python script for downloading m3u8 streams and videos using yt-dlp with pre-configured fake headers to avoid blocking.

## Features

- 🚀 **Pre-configured fake headers** - Automatically uses realistic browser headers
- 🎯 **Interactive mode** - Simple prompts for URL and filename
- 📁 **Auto file extension** - Automatically adds .mp4 extension
- 🔧 **Customizable headers** - Override default headers if needed
- 🍪 **Cookie support** - Use cookie files for protected content
- 📊 **Progress tracking** - Real-time download progress

## Installation

1. **Clone or download the script:**
```bash
git clone <repository-url>
cd rophimdowloader
```

2. **Create virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install yt-dlp
```

## Usage

### Interactive Mode (Recommended)

Simply run the script without arguments:

```bash
python rpdownloader.py
```

The script will prompt you for:
- 🔗 **Video URL** (.m3u8 or page containing stream)
- 📁 **Filename** (automatically adds .mp4 extension)

### Command Line Mode

**Basic usage:**
```bash
python rpdownloader.py "https://example.com/video.m3u8" -o "my_video"
```

**With custom headers:**
```bash
python rpdownloader.py "https://example.com/video.m3u8" \
  -o "video.mp4" \
  --user-agent "Custom User Agent" \
  --referer "https://custom-site.com/"
```

**With cookies:**
```bash
python rpdownloader.py "https://example.com/video.m3u8" \
  -o "video.mp4" \
  --cookies "cookies.txt"
```

## Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `url` | URL .m3u8 or page containing stream | Required |
| `-o, --output` | Output filename | `video.mp4` |
| `--user-agent` | Custom User-Agent (overrides default) | Pre-configured |
| `--referer` | Custom Referer (overrides default) | Pre-configured |
| `--cookies` | Cookie file path | None |
| `-i, --interactive` | Run in interactive mode | Auto-detected |

## Pre-configured Headers

The script automatically uses these headers to mimic a real browser:

```python
{
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
    "Referer": "https://goatembed.com/",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1"
}
```

## Examples

### Download from m3u8 stream
```bash
python rpdownloader.py "https://quetinuk271.site/hls/GzTL9WPH19gA08EFmfga5Du-6JOJACt3NScx4UmfMRF3kQXWj1xUNMIezN4HmPwuYBI5+523um6-fhrjpFZTag==/aW5kZXgtZjEtdjEtYTEubTN1OA==.m3u8" -o "movie"
```

### Interactive download
```bash
python rpdownloader.py
# Enter URL when prompted
# Enter filename when prompted
```

### Download with custom referer
```bash
python rpdownloader.py "https://example.com/video.m3u8" \
  -o "video.mp4" \
  --referer "https://example.com/"
```

## Requirements

- Python 3.6+
- yt-dlp
- Virtual environment (recommended)

## Troubleshooting

### Common Issues

1. **"URL cannot be empty"** - Make sure you provide a valid URL
2. **"Download error"** - Check if the URL is accessible or try different headers
3. **Permission denied** - Make sure you have write permissions in the current directory

### Tips

- Use interactive mode for easier usage
- If downloads fail, try using custom headers
- For protected content, use cookie files
- Check the URL in a browser first to ensure it's accessible

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues and enhancement requests!
