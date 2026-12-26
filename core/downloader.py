
import subprocess
import sys
from pathlib import Path

import truststore

from config import (
    DOWNLOAD_FOLDER,
    AUDIO_FORMATS,
    EXTRACTOR_RETRIES,
    FRAGMENT_RETRIES,
    JS_RUNTIME,
    RETRIES,
    RETRY_SLEEP,
)

from core.process_control import DownloadController

truststore.inject_into_ssl()


QUALITY_OPTIONS = {
    "1": ("0", "Best quality"),
    "2": ("320", "320 kbps"),
    "3": ("192", "192 kbps"),
    "4": ("128", "128 kbps"),
}


def select_format():

    print("\nSelect audio format:")

    for key, (extension, label) in AUDIO_FORMATS.items():
        print(f"{key}. {label}")

    while True:

        choice = input("\nEnter choice (1-5): ").strip()

        if choice in AUDIO_FORMATS:
            return AUDIO_FORMATS[choice][0]

        print("Invalid choice. Try again.")


def select_quality():

    print("\nSelect audio quality:")

    for key, (_, label) in QUALITY_OPTIONS.items():
        print(f"{key}. {label}")

    while True:

        choice = input("\nEnter choice (1-4): ").strip()

        if choice in QUALITY_OPTIONS:
            return QUALITY_OPTIONS[choice][0]

        print("Invalid choice. Try again.")


def build_download_command(url: str, audio_format: str, quality: str):

    output_template = str(
        Path(DOWNLOAD_FOLDER) / "%(title)s.%(ext)s"
    )

    command = [
        sys.executable,
        "-m", "yt_dlp",

        "--js-runtimes", JS_RUNTIME,

        "--format", "bestaudio/best",

        "--extract-audio",
        "--audio-format", audio_format,

        "--output", output_template,

        "--no-playlist",

        "--continue",
        "--part",
        "--newline",

        "--embed-metadata",

        "--retries", str(RETRIES),
        "--fragment-retries", str(FRAGMENT_RETRIES),
        "--extractor-retries", str(EXTRACTOR_RETRIES),

        "--retry-sleep", RETRY_SLEEP,
    ]

    # Quality selection applies to lossy formats.
    if audio_format in ("mp3", "m4a", "opus"):
        command.extend([
            "--audio-quality", quality
        ])

    command.append(url)

    return command


def download_audio(url: str, audio_format: str, quality: str) -> bool:

    command = build_download_command(
        url,
        audio_format,
        quality
    )

    controller = None

    print("\nStarting download...")
    print("Audio format:", audio_format.upper())
    print("Audio quality:", quality)
    print("Save folder:", DOWNLOAD_FOLDER)

    print("\nCONTROLS: P = Pause | R = Resume | Q = Stop")

    try:

        process = subprocess.Popen(command)

        controller = DownloadController(process)
        controller.start_listener()

        return_code = process.wait()

        print("\n" + "=" * 55)

        if controller.stopped:
            print("DOWNLOAD STOPPED.")

        elif return_code == 0:
            print("DOWNLOAD COMPLETED SUCCESSFULLY!")

        else:
            print("DOWNLOAD FAILED.")
            print("Exit code:", return_code)

        print("=" * 55)
        print("\nSave location:", DOWNLOAD_FOLDER)

        return return_code == 0 and not controller.stopped

    except KeyboardInterrupt:

        if controller is not None:
            controller.stop()

        print("\nDownload interrupted.")
        return False

    except Exception as error:

        print("\nERROR:", error)
        return False

    finally:

        if controller is not None:
            controller.close_listener()
