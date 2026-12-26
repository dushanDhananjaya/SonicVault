# SonicVault 🎵
 
**A Python-powered YouTube audio downloader for Windows**
 
SonicVault is a command-line audio downloader powered by [yt-dlp](https://github.com/yt-dlp/yt-dlp) and [FFmpeg](https://ffmpeg.org/). It downloads the audio from a YouTube video and saves it in your chosen format.
 
## ✨ Features
 
- 🎵 Download audio from YouTube videos.
- 🎧 Save as MP3, M4A, WAV, FLAC or OPUS.
- ⚙️ Choose an audio quality for MP3, M4A and OPUS.
- ⏸️ Pause, resume or stop a download from the keyboard.
- 🔄 Automatic retries for temporary download errors.
- 📁 Files are saved to a single download folder.
- 🔁 Download several videos, one at a time, in one session.
- 🏷️ Embed audio metadata.
 
## 📋 Requirements
 
- **Windows** (keyboard controls use `msvcrt`)
- Python 3.10 or later
- Node.js 22 or later
- FFmpeg
- Git (optional)
 
## 🚀 Installation
 
### 1. Clone the repository
 
```bash
git clone https://github.com/dushanDhananjaya/SonicVault.git
cd SonicVault
```
 
### 2. Create and activate a virtual environment
 
```bash
python -m venv venv
```
 
**Windows CMD:**
 
```bash
venv\Scripts\activate
```
 
**PowerShell:**
 
```powershell
.\venv\Scripts\Activate.ps1
```
 
### 3. Install dependencies
 
```bash
python -m pip install -U psutil truststore "yt-dlp[default]"
```
 
### 4. Install FFmpeg
 
```bash
winget install --id Gyan.FFmpeg.Shared -e
```
 
Or download it from <https://ffmpeg.org/download.html> and add it to your `PATH`.
 
### 5. Verify the installation
 
Open a new terminal, then run:
 
```bash
python --version
node --version
ffmpeg -version
```
 
## ▶️ Usage
 
With the virtual environment activated, run:
 
```bash
python main.py
```
 
1. Select **1** in the main menu and press Enter.
2. Paste a YouTube video URL.
3. Select an audio format.
4. Select an audio quality.
 
Playlists are not downloaded. If a video URL also points to a playlist, only the video is saved.
 
### Keyboard controls
 
These work during a download, without pressing Enter.
 
| Key | Action |
|---|---|
| `P` | Pause |
| `R` | Resume |
| `Q` | Stop |
 
## 🎧 Formats and Quality
 
| Format | Type | Quality setting |
|---|---|---|
| MP3 | Lossy | Applied |
| M4A | Lossy | Applied when converting |
| OPUS | Lossy | Applied when converting |
| WAV | Uncompressed | Ignored |
| FLAC | Lossless compression | Ignored |
 
| Option | Quality |
|---|---|
| 1 | Best (VBR) |
| 2 | 320 kbps |
| 3 | 192 kbps |
| 4 | 128 kbps |
 
The app currently asks for a quality for every format, including WAV and FLAC. If the source audio already matches the format you chose, it may be kept without re-encoding.
 
**Note:** Converting cannot improve on the source audio. WAV, FLAC or a higher bitrate only make the file larger.
 
## 📂 Download Location
 
Files are saved in the project folder:
 
```text
YouTube_Downloads/
```
 
## 🗂️ Project Structure
 
```text
SonicVault/
├── main.py                 # Entry point
├── config.py               # Settings and supported formats
├── cli/menu.py             # Menu and user input
├── core/downloader.py      # Builds and runs the yt-dlp command
└── core/process_control.py # Pause, resume and stop
```
 
## ⚠️ Disclaimer
 
SonicVault is an independent personal project intended for educational and personal use.
 
- Respect YouTube's Terms of Service.
- Only download content you have permission to download.
- Respect copyright laws and content creators' rights.
- SonicVault does not host or distribute downloaded content.
 
## 📜 License
 
This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.
 
## 🙌 Acknowledgements
 
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [FFmpeg](https://ffmpeg.org/)
- [psutil](https://github.com/giampaolo/psutil)
- [truststore](https://github.com/sethmlarson/truststore)
 