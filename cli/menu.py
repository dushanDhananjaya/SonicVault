
from config import APP_NAME, DOWNLOAD_FOLDER
from core.downloader import download_audio, select_quality


def print_header():
    print("\n" + "=" * 55)
    print(f"{APP_NAME:^55}")
    print("=" * 55)


def download_single_video():
    print_header()

    url = input("\nPaste YouTube URL: ").strip()

    if not url:
        print("Invalid URL.")
        return

    quality = select_quality()

    download_audio(url, quality)


def run_menu():

    while True:

        print_header()

        print("1. Download a video")
        print("2. Exit")

        choice = input("\nSelect option (1-2): ").strip()

        if choice == "1":

            download_single_video()

        elif choice == "2":

            print("\nExiting YouTube MP3 Downloader...")
            break

        else:

            print("Invalid choice. Please select 1 or 2.")

        print("\nSave folder:", DOWNLOAD_FOLDER)

        input("\nPress Enter to return to the main menu...")

    print("\nProgram finished.")
