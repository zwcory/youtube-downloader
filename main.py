import argparse
import yt_dlp
import sys

def download_video(url, output_path='downloads'):
    """Download video in best quality"""
    ydl_opts = {
        'format': 'best',
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        'quiet': False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading video from: {url}")
            ydl.download([url])
            print("✓ Video download complete!")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

def download_audio(url, output_path='downloads'):
    """Download and convert to MP3"""
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        'quiet': False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading audio from: {url}")
            ydl.download([url])
            print("✓ Audio download complete!")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description='Download YouTube videos or audio',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
            Examples:
            %(prog)s https://youtube.com/watch?v=... -t video
            %(prog)s https://youtube.com/watch?v=... -t audio -o ~/Music
                """
    )

    parser.add_argument('url', help='YouTube video URL')
    parser.add_argument(
        '-t', '--type',
        choices=['video', 'audio', 'v', 'a'],
        required=True,
        help='Download type: video/v or audio/a'
    )
    parser.add_argument(
        '-o', '--output',
        default='downloads',
        help='Output directory (default: downloads)'
    )

    args = parser.parse_args()

    # Normalize type argument
    download_type = args.type
    if download_type in ['v', 'video']:
        download_video(args.url, args.output)
    elif download_type in ['a', 'audio']:
        download_audio(args.url, args.output)

if __name__ == '__main__':
    main()