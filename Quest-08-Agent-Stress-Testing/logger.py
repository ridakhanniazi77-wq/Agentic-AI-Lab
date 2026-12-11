
import json
import os
from datetime import datetime


LOG_FOLDER = os.path.join(os.path.dirname(__file__), "output")
LOG_FILE = os.path.join(LOG_FOLDER, "tool_calls.log")


def log_tool_call(tool_name, status, details=""):
    os.makedirs(LOG_FOLDER, exist_ok=True)

    log_entry = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "tool": tool_name,
        "status": status,
        "details": details
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(log_entry) + "\n")

    print(f"[LOGGER] Recorded tool call: {tool_name} - {status}")


def read_tool_logs():
    if not os.path.exists(LOG_FILE):
        return []

    logs = []

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                logs.append(json.loads(line))

    return logs


if __name__ == "__main__":
    log_tool_call(
        "planner",
        "success",
        "Weekly content plan created."
    )

    log_tool_call(
        "researcher",
        "success",
        "Collected brand research sources."
    )

    log_tool_call(
        "writer",
        "success",
        "Generated blog, three social posts, and newsletter."
    )

    log_tool_call(
        "reviewer",
        "needs_revision",
        "Found unsupported claims."
    )

    print("\nTOOL CALL LOG")
    print("=" * 45)

    for entry in read_tool_logs():
        print(entry)
