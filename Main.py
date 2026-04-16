import pygame
import speech_recognition as sr
import os
import asyncio
import edge_tts
import webbrowser



# Initialize pygame mixer once for high-quality audio playback
pygame.mixer.init()

r = sr.Recognizer()
r.energy_threshold = 250   # Slightly lower for better pick-up
r.dynamic_energy_threshold = True
r.pause_threshold = 0.6    # Slightly more time for natural pauses
r.non_speaking_duration = 0.3 # Snappier response



async def speak(audio, voice="en-US-AvaNeural", rate="-10%", pitch="-5Hz"):
    """Speaks using premium Edge-TTS neural voices with customized speed and pitch."""
    if not audio.strip():
        return
    
    print(f"Bujji: {audio}")
    temp_file = f"voice_temp_{os.getpid()}_{int(asyncio.get_event_loop().time() * 1000)}.mp3"
    
    try:
        # Fixed pitch format (using Hz instead of %)
        communicate = edge_tts.Communicate(audio, voice, rate=rate, pitch=pitch)
        await communicate.save(temp_file)
        
        # Load and play using pygame
        pygame.mixer.music.load(temp_file)
        pygame.mixer.music.play()
        
        # Wait for audio to finish, but allow interruption
        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.05)  # More frequent checks for responsiveness
            
    except asyncio.CancelledError:
        pygame.mixer.music.stop()
        # No print here to keep the console clean during fast interruptions
        raise
    except Exception as e:
        print(f"Bujji voice error: {e}")
    finally:
        try:
            pygame.mixer.music.unload()
            if os.path.exists(temp_file):
                os.remove(temp_file)
        except:
            pass




# Reading Microphone as source
# listening the speech and store in audio_text variable
# Global variable to track the current speaking task
current_speak_task = None

def command(source):
    """Listens for audio and converts to text using Google Speech Recognition."""
    try:
        print("\n[Listening...]", end="\r")
        # Wait for speech
        audio_text = r.listen(source, timeout=10, phrase_time_limit=15)
        print("[Processing...]", end="\r")

        request = r.recognize_google(audio_text)
        return request
    except (sr.WaitTimeoutError, sr.UnknownValueError):
        return None
    except Exception as e:
        if "internet" in str(e).lower() or "connection" in str(e).lower():
            print("Network Issue:", e)
        return None




async def main_process():
    global current_speak_task
    
    # Keeping the microphone open for faster listening transitions
    with sr.Microphone() as source:
        print("Calibrating ears (Coding Club Inauguration Mode)...")
        # Increasing noise sensitivity adjustment for better accuracy
        r.adjust_for_ambient_noise(source, duration=2)
        
        # Initial status
        current_speak_task = asyncio.create_task(speak("System ready for coding club inauguration."))
        
        while True:
            try:
                # Use thread executor to listen without blocking the async event loop
                loop = asyncio.get_event_loop()
                req_text = await loop.run_in_executor(None, command, source)
                
                if not req_text:
                    continue
                
                req = req_text.lower()
                print(f"Heard: {req}")

                # Since we are using 'await' for speak(), the process naturally waits.
                # If we were using background tasks, we would cancel them here.

                # --- SPECIFIC EVENT LOGIC ---
                
                # 1. First Invoke (Greeting)
                if any(word in req for word in ["hi", "hello", "hey", "hii"]):
                    response = (
                        "Good afternoon sir, and everyone present here. "
                        "Today is a very valuable and memorable day, and we are here to inaugurate this special event. "
                        "I am your AI Assistant, and it gives me great pleasure to welcome you all. "
                        "Today, we are not just opening a club, we are starting a journey of innovation, creativity, and technology. "
                        "Now, I would like to proudly reveal the name of this initiative. "
                        "I humbly request our respected Principal to kindly announce the name of the club."
                    )
                    # Premium deep female "baz" style voice
                    print("Bujji: [Speaking...] Voice detection paused.")
                    await speak(response, voice="en-US-AvaNeural", rate="-5%", pitch="-10Hz")
                    print("Bujji: [Ready] Voice detection active.")
                
                # 2. Inauguration Command (Listening for Principal's announcement)
                elif any(word in req for word in ["coding club", "coding", "start", "launch", "yukthi", "yukti", "yukte", "yukthe", "ukti", "ukthi", "yucti", "yucthi", "inaugurate", "reveal", "yu", "yug"]):
                    async def run_inauguration():
                        # Path to the portal file with correct formatting for Windows
                        portal_path = os.path.abspath("portal/index.html").replace("\\", "/")
                        
                        # Assistant speaks FIRST
                        await speak("The coding club yukti is now officially launched. Welcome to the future.", pitch="-15Hz")
                        
                        # Open browser AFTER speaking ends
                        print(f"Opening browser to: file://{portal_path}")
                        webbrowser.open(f"file://{portal_path}")
                    
                    print("Bujji: [Launching Portal...] Voice detection paused.")
                    await run_inauguration()
                    print("\n" + "="*50)
                    print("CEREMONY LAUNCHED - Voice assistance concluded.")
                    print("="*50 + "\n")
                    break # This stops the loop permanently until restart

                else:
                    # Fallback: Ignore unknown speech to prevent distractions during the event
                    print(f"Ignored: {req}")

                # Small delay to prevent catching own echo or feedback
                await asyncio.sleep(0.5)

            except Exception as e:
                print(f"Process error: {e}")
                await asyncio.sleep(0.1)







if __name__ == "__main__":
    asyncio.run(main_process())
