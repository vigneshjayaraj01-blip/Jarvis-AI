import json

MEMORY_FILE = "data/memory.json"

def remember(key, value):

    try:
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
    except:
        data = {}

    data[key] = value

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f)

def recall(key):

    try:
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)

        return data.get(key)

    except:
        return None

