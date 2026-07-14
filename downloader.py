from yt_dlp import YoutubeDL

def download_audio(video_url):
    ydl_opts = {
        'format':'bestaudio/best', 
        'outtmpl':'uploads/%(id)s.%(ext)s',
        'ffmpeg_location': r'C:\Users\samue\AppData\Local\Microsoft\WinGet\Links',
        "extractor_args": {
        "youtube": {
            "player_client": ["android"]
        }},
        'postprocessors': [{ 
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],  
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url,download=True)
        print("Title:",info["title"])
        return f"uploads/{info['id']}.mp3"
    
