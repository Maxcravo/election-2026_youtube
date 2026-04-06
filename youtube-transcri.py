import yt_dlp

url = 'https://www.youtube.com/watch?v=mNvdp6dkil0'

ydl_opts = {
    'format': 'bestvideo+bestaudio/best',  # Downloads best quality available
    'outtmpl': '%(title)s.%(ext)s',        # Names the file after the video title
    "--cookies": "firefox:cookies.sqlite",              # Uses cookies from Chrome for authenticated access
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])
