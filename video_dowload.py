import os
import subprocess

COOKIE_FILE = "firefox:cookies.sqlite"


def is_sqlite_file(path: str) -> bool:
    try:
        with open(path, "rb") as fp:
            return fp.read(16).startswith(b"SQLite format 3")
    except OSError:
        return False


def download_video_url(url: str):
    # -x: extract audio; --audio-format mp3: convert to mp3
    # Output to the local directory with title-based file name.
    # if os.path.exists(COOKIE_FILE) and is_sqlite_file(COOKIE_FILE):
    #     raise RuntimeError(
    #         f"The cookie file '{COOKIE_FILE}' appears to be a Chrome/Chromium SQLite database. "
    #         "yt-dlp --cookies expects a Netscape formatted cookie file. "
    #         "Use --cookies-from-browser or convert the cookie DB to a Netscape cookie jar."
    #     )

    out_template = "%(title)s.%(ext)s"
    process = subprocess.run(
        ["yt-dlp", "--cookies", "firefox:" + COOKIE_FILE, "-x", "--audio-format", "mp3", "-o", out_template, url],
        capture_output=True,
        text=True,
        errors="replace",
    )

    print("stdout:\n", process.stdout)
    print("stderr:\n", process.stderr)

    if process.returncode != 0:
        raise RuntimeError(f"yt-dlp failed (code {process.returncode})")


if __name__ == "__main__":
    download_video_url("https://www.youtube.com/watch?v=aMp4CQpf_HQ")