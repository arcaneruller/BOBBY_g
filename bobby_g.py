import argparse
import sys
from pathlib import Path

import yt_dlp


def get_video_info(url: str) -> None:
    ydl_opts = {"quiet": True, "no_warnings": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        print(f"Title:    {info.get('title')}")
        print(f"Channel:  {info.get('uploader')}")
        print(f"Duration: {info.get('duration')} sec")
        print(f"Views:    {info.get('view_count')}")


def download_media(
    url: str,
    audio_only: bool = False,
    output_dir: str = "downloads",
) -> None:
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    ydl_opts = {
        "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
        "quiet": False,
    }
    if audio_only:
        ydl_opts["format"] = "bestaudio/best"
        ydl_opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ]
    else:
        ydl_opts["format"] = "best"

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def main() -> None:
    parser = argparse.ArgumentParser(
        description="BOBBY_g — YouTube CLI utility"
    )
    parser.add_argument("--url", help="YouTube video URL to download")
    parser.add_argument(
        "--info",
        help="YouTube video URL to inspect metadata",
    )
    parser.add_argument(
        "--audio",
        action="store_true",
        help="Extract audio as MP3",
    )
    parser.add_argument(
        "--output",
        default="downloads",
        help="Output directory",
    )
    args = parser.parse_args()

    if args.info:
        get_video_info(args.info)
    elif args.url:
        download_media(
            args.url,
            audio_only=args.audio,
            output_dir=args.output,
        )
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
