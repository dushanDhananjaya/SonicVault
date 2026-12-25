
# SonicVault 🎵

**A Python-powered YouTube Audio Downloader**

SonicVault is a simple Python-based audio downloader powered by [yt-dlp](https://github.com/yt-dlp/yt-dlp) and [FFmpeg](https://ffmpeg.org/). It allows users to download audio from YouTube videos and convert it into MP3 format with selectable audio quality.

## ✨ Features

- 🎵 Download audio from YouTube videos.
- 🎧 Convert audio to MP3 format.
- ⚙️ Select audio quality:
  - Best VBR quality
  - 320 kbps
  - 192 kbps
  - 128 kbps
- ⏸️ Pause downloads.
- ▶️ Resume downloads.
- ⏹️ Stop downloads.
- 🔄 Automatic retries for temporary download errors.
- 📁 Automatically organize downloaded files.
- 🔁 Download multiple videos in one session.
- 🏷️ Embed audio metadata.
- ⚡ Non-blocking keyboard controls.

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **yt-dlp** – YouTube video and audio extraction.
- **FFmpeg** – Audio conversion and metadata processing.
- **psutil** – Process management and pause/resume functionality.
- **truststore** – Uses the Windows certificate trust store.
- **msvcrt** – Non-blocking keyboard input on Windows.

## 📋 Requirements

Before running SonicVault, make sure you have installed:

- Python 3.10 or later
- Node.js 22 or later
- FFmpeg
- Git (optional)

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/dushanDhananjaya/SonicVault.git
```

### 2. Navigate to the project folder

```bash
cd SonicVault
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows CMD:**

```bash
venv\Scripts\activate
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -U psutil truststore "yt-dlp[default]"
```

### 6. Install FFmpeg

Download FFmpeg from:

https://ffmpeg.org/download.html

Make sure FFmpeg is added to your system PATH.

### 7. Verify installations

```bash
python --version
node --version
ffmpeg -version
```

## ▶️ Usage

Run SonicVault using:

```bash
python youtube_downloader.py
```

Paste a YouTube video URL when prompted and select your preferred MP3 quality.

### Keyboard Controls

| Key | Function |
|---|---|
| `P` | Pause download |
| `R` | Resume download |
| `Q` | Stop download |
| `1` | Download another video (main menu) |
| `2` | Exit application (main menu) |

Keyboard controls work without pressing Enter.

## 📂 Download Location

All downloaded MP3 files are automatically saved inside:

```text
YouTube_Downloads/
```

## ⚙️ Audio Quality

| Option | Quality |
|---|---|
| 1 | Best VBR quality |
| 2 | 320 kbps |
| 3 | 192 kbps |
| 4 | 128 kbps |

**Note:** MP3 conversion cannot improve the original audio quality. The final quality also depends on the source audio.

## ⚠️ Disclaimer

SonicVault is an independent personal project intended for educational and personal use.

- Respect YouTube's Terms of Service.
- Only download content you have permission to download.
- Respect copyright laws and content creators' rights.
- SonicVault does not host or distribute downloaded content.

## 📜 License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

## 🙌 Acknowledgements

- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [FFmpeg](https://ffmpeg.org/)
- [psutil](https://github.com/giampaolo/psutil)
- [truststore](https://github.com/sethmlarson/truststore)

---

**Made with ❤️ using Python**
