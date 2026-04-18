import os
import re
import shutil
from mutagen.mp3 import MP3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOUBLES_DIR = os.path.join(BASE_DIR, "doubles")

os.makedirs(DOUBLES_DIR, exist_ok=True)

def normalize_name(name):
    name = name.lower()
    name = re.sub(r"\s*\(\d+\)(?=\.mp3$)", "", name)
    return name

def get_duration(path):
    try:
        audio = MP3(path)
        return round(audio.info.length, 2)
    except:
        return None

files = [f for f in os.listdir(BASE_DIR) if f.lower().endswith(".mp3")]

seen = {}

for file in files:

    path = os.path.join(BASE_DIR, file)
    size = os.path.getsize(path)
    duration = get_duration(path)

    norm = normalize_name(file)

    key = (norm, size, duration)

    if key not in seen:
        seen[key] = file
        continue

    original = seen[key]

    dest = os.path.join(DOUBLES_DIR, file)

    print("\n===================================")
    print("ORIGINAL  :", original)
    print("DUPLICATE :", file)
    print("SIZE KB   :", size // 1024)
    print("DURATION  :", duration)
    print("-----------------------------------")

    shutil.move(path, dest)

    print("MOVED TO  :", dest)
    print("===================================\n")
