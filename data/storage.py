import json 

def save_to_json(tracks, filename="tracks.json"):
    with open(filename, "w", encoding="utf-8") as json_file:
        json.dump(tracks, json_file, ensure_ascii=False, indent=4)
    print(f"Data saved to file {filename}")


def load_from_json(filename="tracks.json"):
    try:
        with open(filename, "r", encoding="utf-8") as json_file:
            return json.load(json_file)
    except FileNotFoundError:
        print("File not found")
        return []