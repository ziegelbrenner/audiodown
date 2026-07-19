import subprocess
from pathlib import Path

YT_DLP = "yt-dlp"
URL_LIST_FILE = "urls.txt"
OUTPUT_DIR = "downloads"
COOKIES_FILE = "cookies.txt"  # optional, wenn vorhanden

def main():
    Path(OUTPUT_DIR).mkdir(exist_ok=True)

    try:
        with open(URL_LIST_FILE, "r", encoding="utf-8") as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"❌ Datei '{URL_LIST_FILE}' nicht gefunden!")
        return

    print(f"🔍 {len(urls)} URLs gefunden.\n")

    for i, url in enumerate(urls, start=1):
        print(f"▶ ({i}/{len(urls)}) Lade herunter:\n   {url}")

        cmd = [
            YT_DLP,
            "--continue",
            "--no-overwrites",
            "--remote-components", "ejs:github",
            "--js-runtimes", "node",
            "-f", "bestaudio/best",
            "-o", f"{OUTPUT_DIR}/%(title)s.%(ext)s",
            url
        ]

        if Path(COOKIES_FILE).exists():
            cmd[5:5] = ["--cookies", COOKIES_FILE]

        try:
            subprocess.run(cmd, check=True)
            print(" ✔ Färtig\n")
        except subprocess.CalledProcessError:
            print(" ❌ Fehler beim Download, übersprungen.\n")
        except Exception as e:
            print(f" ❌ Unerwarteter Fehler: {e}\n")

if __name__ == "__main__":
    main()
