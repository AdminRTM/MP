import os
from mutagen.easyid3 import EasyID3

def scan_folder(folder):
    tracks = []
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.lower().endswith(".mp3"):
                full_path = os.path.join(root, file)

                try:
                    audio = EasyID3(full_path)
                    title = audio.get("title", ["Unknown title"])[0]
                    artist = audio.get("artist", ["Unknown artist"])[0]


                    track_info = {
                        "Title" : title,
                        "Artist": artist,
                        "Path"  : full_path
                    }
                    tracks.append(track_info)

                except Exception as e:
                    print(f"Cannot read file - {file}, error - {e}")

    return tracks



