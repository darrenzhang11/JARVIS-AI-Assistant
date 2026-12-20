import json
from pathlib import Path
from datetime import datetime

MEMORY_FILE = Path(__file__).parent / "memory.json"

# Load saved memories
def load_memory():
    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []

# Save new information
def save_memory(information):
    memories = load_memory()

    memories.append({
        "information": information,
        "timestamp": datetime.now().isoformat()
    })

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memories, file, indent=4)

    return f"I will remember that: {information}"

# Retrieve saved information
def recall_memory():
    memories = load_memory()

    if not memories:
        return "No memories have been saved yet."

    return "\n".join(
        memory["information"] for memory in memories
    )

# Delete all saved memories
def clear_memory():
    if MEMORY_FILE.exists():
        MEMORY_FILE.unlink()

    return "All saved memories have been cleared."
