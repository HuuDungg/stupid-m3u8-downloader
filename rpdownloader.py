#huudung
import argparse
import os
from yt_dlp import YoutubeDL

def run(url: str, outname: str, ua: str | None, referer: str | None, cookies: str | None):
    # Pre-configured headers to avoid blocking
    default_headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
        "Referer": "https://goatembed.com/",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
    }
    
    # Override headers if user provides custom ones
    if ua:
        default_headers["User-Agent"] = ua
    if referer:
        default_headers["Referer"] = referer

    ydl_opts = {
        # Output filename
        "outtmpl": outname,
        # Select best quality
        "format": "best/bestvideo+bestaudio",
        # Fake headers
        "http_headers": default_headers,
        # Increase reliability for m3u8 downloads
        "retries": 10,
        "fragment_retries": 10,
        "concurrent_fragment_downloads": 8,
        # Merge to MP4 when possible
        "merge_output_format": "mp4",
        # Cookie file if needed
        "cookiefile": cookies,
        # Show progress
        "progress": True,
        "quiet": False,
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def interactive_mode():
    """Interactive mode - only need URL and filename"""
    print("=== ROPHIM DOWNLOADER ===")
    print("🚀 Interactive mode - Headers pre-configured!")
    print("-" * 50)
    
    # Get URL
    while True:
        url = input("🔗 Enter video URL (.m3u8 or page containing stream): ").strip()
        if url:
            break
        print("❌ URL cannot be empty!")
    
    # Get filename
    while True:
        filename = input("📁 Enter filename (no need for .mp4 extension): ").strip()
        if filename:
            # Auto-add .mp4 extension if not present
            if not filename.endswith('.mp4'):
                filename += '.mp4'
            break
        print("❌ Filename cannot be empty!")
    
    print(f"\n📥 Starting download with fake headers...")
    print(f"🔗 URL: {url}")
    print(f"💾 Save as: {filename}")
    print(f"🤖 User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)...")
    print(f"🌐 Referer: https://goatembed.com/")
    print("-" * 50)
    
    try:
        run(url, filename, None, None, None)  # Use default headers
        print(f"\n✅ Download successful: {filename}")
    except Exception as e:
        print(f"\n❌ Download error: {str(e)}")
        print("💡 Try checking the URL or use command line mode with custom headers")

def main():
    ap = argparse.ArgumentParser(description="Download m3u8 using yt_dlp with pre-configured fake headers")
    ap.add_argument("url", nargs='?', help="URL .m3u8 or page containing stream")
    ap.add_argument("-o", "--output", default="video.mp4", help="Output filename (default: video.mp4)")
    ap.add_argument("--user-agent", dest="ua", default=None, help="User-Agent value (override default header)")
    ap.add_argument("--referer", dest="referer", default=None, help="Referer value (override default header)")
    ap.add_argument("--cookies", dest="cookies", default=None, help="Cookie file path (if needed)")
    ap.add_argument("--interactive", "-i", action="store_true", help="Run in interactive mode")
    args = ap.parse_args()

    # If no arguments or --interactive flag, run interactive mode
    if args.interactive or not args.url:
        interactive_mode()
    else:
        # Auto-add .mp4 extension if not present
        output_name = args.output
        if not output_name.endswith('.mp4'):
            output_name += '.mp4'
        
        print(f"🚀 Downloading with pre-configured fake headers...")
        run(args.url, output_name, args.ua, args.referer, args.cookies)

if __name__ == "__main__":
    main()
