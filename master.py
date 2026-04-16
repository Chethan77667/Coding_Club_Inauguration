import os
import asyncio
import edge_tts
import pygame
import speech_recognition as sr
import webbrowser
import time

# --- CONFIGURATION ---
VOICE = "en-AU-NatashaNeural"
ASSETS_DIR = "assets"
# Ensure the assets directory exists
if not os.path.exists(ASSETS_DIR):
    os.makedirs(ASSETS_DIR)

# Dictionary of phrase keys and their corresponding text for pre-generation
AUDIO_MAP = {
    "init": "System online. Ready for the inauguration.",
    "greeting": "Helle Sir! Shall we inaugurate the coding club now?",
    "inaugurate_portal": "Initiating the inauguration sequence. Opening the coding club portal now.",
    "over_to_you": "The portal is open. Over to you, sir.",
    "efficiency": "I am functioning at peak efficiency and excited for the launch!",
    "identity": "I am Bujji, your AI host for today's inauguration ceremony.",
    "unknown": "I'm sorry, I didn't catch that. Could you repeat?"
}

# --- AUDIO PRE-GENERATION ---
async def pre_generate_audio():
    """Generates all necessary audio files if they don't exist."""
    print("Checking audio assets...")
    for key, text in AUDIO_MAP.items():
        file_path = os.path.join(ASSETS_DIR, f"{key}.mp3")
        if not os.path.exists(file_path):
            print(f"Generating audio for: {key}...")
            communicate = edge_tts.Communicate(text, VOICE)
            await communicate.save(file_path)
    print("All audio assets ready.")

# --- AUDIO PLAYER ---
pygame.mixer.init()

def play_audio(key):
    """Plays a pre-generated audio file from the assets folder."""
    file_path = os.path.join(ASSETS_DIR, f"{key}.mp3")
    if os.path.exists(file_path):
        print(f"Playing: {key}")
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.05)
    else:
        print(f"Error: {file_path} not found.")

# --- SPEECH RECOGNITION ---
r = sr.Recognizer()
r.energy_threshold = 250  # More sensitive for faster pickup
r.dynamic_energy_threshold = True
r.pause_threshold = 0.6    # MUCH FASTER detection of end-of-speech

def listen_fast(source):
    """Listens and converts to text as fast as possible."""
    try:
        # Reduced timeouts for speed
        audio = r.listen(source, timeout=5, phrase_time_limit=10)
        return r.recognize_google(audio).lower()
    except:
        return None

# --- MAIN LOGIC ---
async def main():
    # 1. Prepare assets
    await pre_generate_audio()
    
    # 2. Start Microphone
    with sr.Microphone() as source:
        print("\nCalibrating microphone...")
        r.adjust_for_ambient_noise(source, duration=1)
        
        play_audio("init")
        
        print("\n--- BUJJI MASTER MODE ACTIVE ---")
        print("Ready for Greeting or Inauguration command...")

        while True:
            req = listen_fast(source)
            if not req:
                continue
                
            print(f"Heard: {req}")

            # --- KEYWORD PRIORITY LOGIC ---
            
            # 1. HIGHEST PRIORITY: Inauguration
            # We check this first so if both "hello" and "innograte" are said, this wins.
            if any(word in req for word in ["innograte", "inaugurate", "confirm", "start the club","inauguration"]):
                play_audio("inaugurate_portal")
                
                # Open Browser simultaneously
                print("Action: Opening http://localhost:3000")
                webbrowser.open("http://localhost:3000")
                
                time.sleep(1) # Dramatic pause
                play_audio("over_to_you")
                print("\nEvent Completed. Stopping Bujji...")
                break # Exit the loop and stop the script

            # 2. SECOND PRIORITY: Greetings
            elif any(word in req for word in ["hi", "hello", "hey", "hii"]):
                play_audio("greeting")
                print("Status: Greeting played. Waiting for next command...")

            # 3. OTHER COMMANDS
            elif "who are you" in req:
                play_audio("identity")
            elif "how are you" in req:
                play_audio("efficiency")
            
            # Optional: Short sleep to prevent CPU spike
            await asyncio.sleep(0.1)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopping Bujji...")
