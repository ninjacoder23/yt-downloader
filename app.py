from flask import Flask, render_template, request
import subprocess
import json

app = Flask(__name__)

DOWNLOAD_FOLDER = "downloads"

def get_video_info(url):
    result = subprocess.run(
        ["python", "-m", "yt_dlp", "--dump-json", url],
        capture_output=True,
        text=True
    )
    return json.loads(result.stdout)

@app.route("/", methods=["GET", "POST"])
def index():
    video = None

    if request.method == "POST":
        url = request.form["url"]

        video = get_video_info(url)

        return render_template("index.html", video=video, url=url)

    return render_template("index.html", video=video)

@app.route("/download", methods=["POST"])
def download():
    url = request.form["url"]
    format_type = request.form["format"]

    if format_type == "mp3":
        command = [
            "python", "-m", "yt_dlp", "-x", "--audio-format", "mp3",
            "-o", f"{DOWNLOAD_FOLDER}/%(title)s.%(ext)s",
            url
        ]
    else:
        command = [
           "python", "-m", "yt_dlp", "-f", "best",
            "-o", f"{DOWNLOAD_FOLDER}/%(title)s.%(ext)s",
            url
        ]

    subprocess.Popen(command)  # non-blocking

    return "Download started! 🚀"

if __name__ == "__main__":
    import os

port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)