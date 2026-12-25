
import os
import sys
import time
import subprocess
import threading
import truststore
import msvcrt
import psutil

truststore.inject_into_ssl()

# ==========================================
# CONFIGURATION
# ==========================================

DOWNLOAD_FOLDER = "YouTube_Downloads"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

paused = False
stopped = False
process = None

process_lock = threading.Lock()
keyboard_stop = threading.Event()
keyboard_thread = None

# Keyboard command queue
key_queue = []
key_lock = threading.Lock()


# ==========================================
# KEYBOARD LISTENER
# ==========================================

def keyboard_listener():

    """
    Non-blocking keyboard listener.
    Reads keys without using input().
    """

    while not keyboard_stop.is_set():

        if msvcrt.kbhit():

            key = msvcrt.getwch().lower()

            # Ignore special keys
            if key in ("\x00", "\xe0"):
                if msvcrt.kbhit():
                    msvcrt.getwch()
                continue

            with key_lock:
                key_queue.append(key)

        else:
            time.sleep(0.05)


def get_key():

    """Get next available keyboard command."""

    with key_lock:

        if key_queue:
            return key_queue.pop(0)

    return None


def clear_key_queue():

    with key_lock:
        key_queue.clear()


# ==========================================
# PROCESS TREE
# ==========================================

def get_process_tree():

    if process is None:
        return []

    try:
        root = psutil.Process(process.pid)
        children = root.children(recursive=True)

        return [root] + children

    except psutil.NoSuchProcess:
        return []


# ==========================================
# PAUSE
# ==========================================

def pause_download():

    global paused

    with process_lock:

        if paused or process is None:
            return

        if process.poll() is not None:
            return

        processes = get_process_tree()

        for p in reversed(processes[1:]):

            try:
                p.suspend()

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        try:

            processes[0].suspend()
            paused = True

            print("\n[PAUSED] Download paused.")

        except (IndexError, psutil.NoSuchProcess):
            pass


# ==========================================
# RESUME
# ==========================================

def resume_download():

    global paused

    with process_lock:

        if not paused or process is None:
            return

        processes = get_process_tree()

        for p in processes:

            try:
                p.resume()

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        paused = False

        print("\n[RESUMED] Download continuing...")


# ==========================================
# STOP
# ==========================================

def stop_download():

    global stopped, paused

    with process_lock:

        if process is None or process.poll() is not None:
            return

        stopped = True
        paused = False

        print("\n[STOPPING] Stopping download...")

        processes = get_process_tree()

        for p in reversed(processes[1:]):

            try:
                p.terminate()

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        try:
            process.terminate()

        except Exception:
            pass


# ==========================================
# DOWNLOAD KEY CONTROLS
# ==========================================

def handle_download_keys():

    key = get_key()

    if key is None:
        return

    if key == "p":

        pause_download()

    elif key == "r":

        resume_download()

    elif key == "q":

        stop_download()


# ==========================================
# SELECT MP3 QUALITY
# ==========================================

def select_quality():

    print("\nSelect MP3 quality:")
    print("1. Best VBR quality")
    print("2. 320 kbps")
    print("3. 192 kbps")
    print("4. 128 kbps")

    while True:

        choice = input("\nEnter choice (1-4): ").strip()

        quality_options = {
            "1": "0",
            "2": "320",
            "3": "192",
            "4": "128"
        }

        if choice in quality_options:
            return quality_options[choice]

        print("Invalid choice. Try again.")


# ==========================================
# SINGLE DOWNLOAD
# ==========================================

def youtube_mp3_download():

    global process, paused, stopped

    print("\n" + "=" * 55)
    print("             YOUTUBE MP3 DOWNLOADER")
    print("=" * 55)

    url = input("\nPaste YouTube URL: ").strip()

    if not url:
        print("Invalid URL.")
        return

    quality = select_quality()

    output_template = os.path.join(
        DOWNLOAD_FOLDER,
        "%(title)s.%(ext)s"
    )

    command = [

        sys.executable,
        "-m", "yt_dlp",

        "--js-runtimes", "node",

        "--format", "bestaudio/best",
        "--extract-audio",
        "--audio-format", "mp3",
        "--audio-quality", quality,

        "--output", output_template,
        "--no-playlist",
        "--continue",
        "--part",
        "--newline",
        "--embed-metadata",

        "--retries", "5",
        "--fragment-retries", "5",
        "--extractor-retries", "3",
        "--retry-sleep", "http:5",

        url
    ]

    paused = False
    stopped = False

    clear_key_queue()

    print("\nStarting download...")
    print("MP3 quality:", quality)
    print("Save folder:", os.path.abspath(DOWNLOAD_FOLDER))

    print("\nCONTROLS: P = Pause | R = Resume | Q = Stop")

    try:

        process = subprocess.Popen(command)

        # Monitor download and keyboard simultaneously
        while process.poll() is None:

            handle_download_keys()

            time.sleep(0.05)

        return_code = process.returncode

        print("\n" + "=" * 55)

        if stopped:

            print("DOWNLOAD STOPPED.")

        elif return_code == 0:

            print("DOWNLOAD COMPLETED SUCCESSFULLY!")

        else:

            print("DOWNLOAD FAILED.")
            print("Exit code:", return_code)

        print("=" * 55)

        print("\nSave location:", os.path.abspath(DOWNLOAD_FOLDER))

    except KeyboardInterrupt:

        stop_download()
        print("\nDownload interrupted.")

    except Exception as error:

        print("\nERROR:", error)

    finally:

        process = None
        paused = False
        clear_key_queue()


# ==========================================
# MAIN MENU
# ==========================================

def main():

    global keyboard_thread

    # Start ONE keyboard listener for the entire program
    keyboard_stop.clear()

    keyboard_thread = threading.Thread(
        target=keyboard_listener,
        daemon=True
    )

    keyboard_thread.start()

    try:

        while True:

            youtube_mp3_download()

            print("\n" + "=" * 55)
            print("WHAT WOULD YOU LIKE TO DO NEXT?")
            print("=" * 55)

            print("1. Download another video")
            print("2. Exit")

            while True:

                key = get_key()

                if key == "1":
                    print("1")
                    break

                elif key == "2":
                    print("2")
                    print("\nExiting YouTube MP3 Downloader...")
                    return

                elif key is not None:
                    print("\nInvalid choice. Press 1 or 2: ", end="", flush=True)

                time.sleep(0.05)

    finally:

        keyboard_stop.set()

        if keyboard_thread is not None:
            keyboard_thread.join(timeout=1)

        print("\nProgram finished.")


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":
    main()
