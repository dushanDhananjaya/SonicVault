
import subprocess
import threading
import time

import msvcrt
import psutil


class DownloadController:

    """Handle P/R/Q keyboard controls for one running yt-dlp process."""

    def __init__(self, process: subprocess.Popen):

        self.process = process

        self.paused = False
        self.stopped = False

        self._listener_stop = threading.Event()
        self._listener_thread = None

        self._lock = threading.RLock()

    def _process_tree(self):

        if self.process.poll() is not None:
            return []

        try:

            root = psutil.Process(self.process.pid)

            return [root] + root.children(recursive=True)

        except psutil.NoSuchProcess:

            return []

    def _keyboard_listener(self):

        """Read control keys without using input() during downloads."""

        while not self._listener_stop.is_set():

            if msvcrt.kbhit():

                key = msvcrt.getwch().lower()

                # Ignore special keys
                if key in ("\x00", "\xe0"):

                    if msvcrt.kbhit():
                        msvcrt.getwch()

                    continue

                if key == "p":

                    self.pause()

                elif key == "r":

                    self.resume()

                elif key == "q":

                    self.stop()

            else:

                time.sleep(0.05)

    def start_listener(self):

        self._listener_stop.clear()

        self._listener_thread = threading.Thread(
            target=self._keyboard_listener,
            daemon=True,
            name="download-keyboard-listener"
        )

        self._listener_thread.start()

    def close_listener(self):

        self._listener_stop.set()

        if self._listener_thread is not None:

            self._listener_thread.join(timeout=1)

    def pause(self):

        with self._lock:

            if self.paused or self.process.poll() is not None:
                return

            processes = self._process_tree()

            if not processes:
                return

            for child in reversed(processes[1:]):

                try:
                    child.suspend()

                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass

            try:

                processes[0].suspend()

                self.paused = True

                print("\n[PAUSED] Download paused.")

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

    def resume(self):

        with self._lock:

            if not self.paused or self.process.poll() is not None:
                return

            for proc in self._process_tree():

                try:
                    proc.resume()

                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass

            self.paused = False

            print("\n[RESUMED] Download continuing...")

    def stop(self):

        with self._lock:

            if self.process.poll() is not None:
                return

            self.stopped = True
            self.paused = False

            print("\n[STOPPING] Stopping download...")

            processes = self._process_tree()

            for child in reversed(processes[1:]):

                try:
                    child.terminate()

                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass

            try:
                self.process.terminate()

            except (ProcessLookupError, OSError):
                pass
