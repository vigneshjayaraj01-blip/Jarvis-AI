import subprocess
import os
from datetime import datetime

def execute(command):

    cmd = command.lower()

    if "time" in cmd:
        return datetime.now().strftime("%I:%M %p")

    if "date" in cmd:
        return datetime.now().strftime("%d %B %Y")

    if "battery" in cmd:
        result = subprocess.check_output(
            ["pmset", "-g", "batt"]
        ).decode()

        return result.split("\n")[1]

    if "screenshot" in cmd:
        path = os.path.expanduser(
            "~/Desktop/jarvis_screenshot.png"
        )

        subprocess.run(
            ["screencapture", path]
        )

        return "Screenshot saved to Desktop"

    if "open calculator" in cmd:
        subprocess.run(
            ["open", "-a", "Calculator"]
        )

        return "Opening Calculator"

    return None
