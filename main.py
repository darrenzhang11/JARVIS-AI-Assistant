import os
import threading
import signal
from datetime import datetime
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation, ClientTools
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
from analytics import business_summary
from web_search import search_internet
from memory import save_memory, recall_memory
from computer_control import open_application
from system_control import (
    system_status,
    take_screenshot,
    volume_up,
    volume_down,
    mute_volume,
    lock_computer
)

# Load credentials
load_dotenv()

API_KEY = os.getenv("ELEVENLABS_API_KEY")
AGENT_ID = os.getenv("AGENT_ID")

if not API_KEY or not AGENT_ID:
    raise ValueError("Missing API key or Agent ID.")

# Conversation logging
def save_message(speaker, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("conversation_log.txt", "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {speaker}: {message}\n")

def assistant_message(response):
    print(f"JARVIS: {response}")
    save_message("JARVIS", response)

def user_message(transcript):
    print(f"Darren: {transcript}")
    save_message("Darren", transcript)

    command = transcript.lower().strip().rstrip(".!?")

    shutdown_commands = [
        "shut down",
        "shutdown",
        "jarvis shut down",
        "jarvis, shut down",
        "jarvis shutdown",
        "go offline",
        "jarvis, go offline"
    ]

    if command in shutdown_commands:
        print("Shutdown command detected.")
        threading.Timer(3.0, shutdown_jarvis).start()

# Business analytics tool
def analyze_business(parameters=None):
    print("JARVIS is analyzing business data...")

    try:
        report = business_summary()
        print(report)
        return report
    except Exception:
        return "Unable to analyze the business dataset."

# Register custom tools
# Live internet search tool
def search_web(parameters):
    query = parameters["query"]
    print(f"JARVIS is searching the internet: {query}")

    try:
        results = search_internet(query)
        print(results)
        return results
    except Exception:
        return "Unable to search the internet right now."
# Long-term memory tools
def remember_information(parameters):
    print(f"Received memory parameters: {parameters!r}")

    try:
        information = parameters.get("information")

        if not information:
            print("ERROR: No information received.")
            return "No information was provided to save."

        print(f"JARVIS is saving a memory: {information}")

        result = save_memory(information)
        print(result)
        return result

    except Exception as e:
        print(f"Memory error: {e}")
        return "Unable to save the memory."

def recall_information(parameters=None):
    print("JARVIS is retrieving memories...")
    return recall_memory()
# Voice-controlled shutdown
def shutdown_jarvis(parameters=None):
    print("JARVIS is shutting down...")
    conversation.end_session()
    return "Shutdown complete."
# Computer control tool
def open_app(parameters):
    print(f"Received application parameters: {parameters!r}")

    try:
        name = parameters.get("name")

        if not name:
            return "No application was specified."

        print(f"JARVIS is opening {name}...")
        result = open_application(name)
        print(result)
        return result

    except Exception as e:
        print(f"Application error: {e}")
        return "Unable to open the application."
    # Advanced computer controls
def control_system(parameters):
    print(f"Received system parameters: {parameters!r}")

    try:
        action = parameters.get("action", "").lower().strip()

        actions = {
            "system_status": system_status,
            "screenshot": take_screenshot,
            "volume_up": volume_up,
            "volume_down": volume_down,
            "mute": mute_volume,
            "lock": lock_computer
        }

        if action not in actions:
            return "Unsupported system command."

        result = actions[action]()
        print(result)
        return result

    except Exception as e:
        print(f"System control error: {e}")
        return "Unable to complete the system command."
# Register custom tools
client_tools = ClientTools()
client_tools.register("analyze_business", analyze_business)
client_tools.register("search_web", search_web)
client_tools.register("remember_information", remember_information)
client_tools.register("recall_information", recall_information)
client_tools.register("shutdown_jarvis", shutdown_jarvis)
client_tools.register("open_app", open_app)
client_tools.register("control_system", control_system)
# Connect to ElevenLabs
client = ElevenLabs(api_key=API_KEY)

conversation = Conversation(
    client,
    AGENT_ID,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
    client_tools=client_tools,
    callback_agent_response=assistant_message,
    callback_user_transcript=user_message
)

# Start JARVIS
print("Initializing JARVIS...")
print("All systems operational.")
print("Press Ctrl+C to end the conversation.")

signal.signal(signal.SIGINT, lambda sig, frame: conversation.end_session())

conversation.start_session()
conversation.wait_for_session_end()

print("JARVIS shutting down.")
