import os
from tabulate import tabulate
from logic.scanner import scan_folder
from data.storage import save_to_json
from logic.playlist import create_m3u

def main():
    while True:
        folder = input("Enter path to folder you want to scan: ")
        if os.path.isdir(folder):
            break
        else:
            print("Folder not found")


    print("Scan in progress")

    my_tracks = scan_folder(folder)

    if my_tracks:
        print(f"Finded - {len(my_tracks)}")

        save_to_json(my_tracks)
        create_m3u(my_tracks)

        print(tabulate(my_tracks, headers="keys", tablefmt="grid"))
    else:
        print("Mp3 file not found")


if __name__ == "__main__":
    main()
