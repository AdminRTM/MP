def create_m3u(tracks, filename="my_playlist.m3u"):
    with open(filename, "w", encoding="utf-8") as file:
        for track in tracks:
            file.write(track["Path"] + "\n")
            
    print(f"Playlist {filename} Successfully created")
