#!/usr/bin/env python3

import os
import sys
import subprocess

def summon_overlord():
    print("🎧 Music by MegatronK9 — Offline. Pure. FOSS.")

def list_music_files():
    # Search common Android storage paths
    search_paths = [
        "/sdcard",
        "/storage/emulated/0",
        os.path.expanduser("~/storage")
    ]
    found = []
    for path in search_paths:
        if os.path.exists(path):
            for root, dirs, files in os.walk(path):
                for file in files:
                    if file.lower().endswith(".mp3"):
                        found.append(os.path.join(root, file))
    return found

def play_music(full_path):
    print(f"🔥 Now playing: {os.path.basename(full_path)}")
    subprocess.run(["termux-media-player", "play", full_path])

if __name__ == "__main__":
    summon_overlord()
    files = list_music_files()
    if not files:
        print("⚠️ No MP3 files found on device.")
        sys.exit()

    print("\n🎶 Choose a track:")
    for i, f in enumerate(files):
        print(f"{i+1}. {os.path.basename(f)}")

    choice = input("\nEnter track number: ")
    try:
        index = int(choice) - 1
        if 0 <= index < len(files):
            play_music(files[index])
        else:
            print("❌ Invalid choice. Ritual aborted.")
    except ValueError:
        print("❌ Invalid input. Ritual aborted.")
