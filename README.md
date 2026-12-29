# BOBBY_g

Lightweight open-source Python CLI utility for automating YouTube workflows:
fetching video metadata, extracting audio, and downloading videos in selected formats.

## Installation

```bash
git clone https://github.com/arcaneruller/BOBBY_g.git
cd BOBBY_g
pip install -r requirements.txt
```

Audio extraction requires [FFmpeg](https://ffmpeg.org/) on your `PATH`.

## Usage

Show video metadata:

```bash
python main.py --info "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Download the best available video format:

```bash
python main.py --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Choose a format with a yt-dlp format selector:

```bash
python main.py --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -f "bestvideo+bestaudio/best"
```

Extract MP3 audio:

```bash
python main.py --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --audio
```
