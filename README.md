# YouTube Audio Downloader
### achtung - diese überschrift ist eine testdings
Ein Skript zum Herunterladen von Audio-Dateien von YouTube-Videos mit **yt-dlp**.

## Voraussetzungen

- Python 3.7+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) (muss im System-Pfad verfügbar sein)
- Optional: Node.js (für bestimmte YouTube-Formate)

Installiere die Abhängigkeiten mit:
```bash
pip install yt-dlp
```

## Verwendung

1. **URLs vorbereiten**:
   - Trage die YouTube-URLs in die Datei `urls.txt` ein (eine URL pro Zeile).

2. **Optional: Cookies für altersbeschränkte Inhalte**:
   - Lege eine `cookies.txt`-Datei im selben Verzeichnis ab (z. B. exportiert aus dem Browser).

3. **Skript ausführen**:
   ```bash
   python yt-audio.py
   ```

4. **Ausgabe**:
   - Die heruntergeladenen Audiodateien werden im Ordner `downloads/` gespeichert.

## Skript-Optionen

- **Format**: `bestaudio/best` (beste verfügbare Audioqualität)
- **Fortsetzen**: Unterbrochene Downloads werden automatisch fortgesetzt (`--continue`)
- **Keine Überschreibung**: Bestehende Dateien werden nicht überschrieben (`--no-overwrites`)

## Verzeichnisstruktur

```
audiodown/
├── yt-audio.py      # Hauptskript
├── urls.txt         # Liste der YouTube-URLs
├── cookies.txt      # Optional: Browser-Cookies
├── downloads/       # Ausgabeverzeichnis für Audiodateien
└── temp/            # Temporäre Dateien (z. B. für Konvertierung)
```

## Hinweise

- Das Skript verwendet **yt-dlp** als Backend.
- Für DRM-geschützte Inhalte oder altersbeschränkte Videos sind Cookies erforderlich.
- Die Ausgabedateien behalten den Originaltitel des Videos.


