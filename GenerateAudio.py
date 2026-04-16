import asyncio
import edge_tts
import os

async def generate_audio_script():
    """
    Script to generate an MP3 audio file from text using a selected voice.
    """
    print("="*40)
    print("      EDGE-TTS AUDIO GENERATOR (Top 20 Voices)")
    print("="*40)

    try:
        # 1. Fetch and Filter voices
        print("\n[1/3] Loading high-quality voices...")
        all_voices = await edge_tts.list_voices()
        
        # Curated list of high-quality "best" voices (vibrant, natural-sounding neural voices)
        best_voice_names = [
            "en-US-AvaNeural", "en-US-AndrewNeural", "en-US-EmmaNeural", "en-US-BrianNeural",
            "en-GB-SoniaNeural", "en-GB-RyanNeural", "en-GB-ThomasNeural", "en-AU-NatashaNeural",
            "en-AU-WilliamNeural", "en-IN-NeerjaNeural", "en-IN-PrabhatNeural", "en-US-JennyNeural",
            "en-US-GuyNeural", "en-US-AriaNeural", "en-US-ChristopherNeural", "en-US-EricNeural",
            "en-US-MichelleNeural", "en-US-RogerNeural", "en-CA-ClaraNeural", "en-CA-LiamNeural"
        ]

        # Filter the fetched voices to matches in our curated list
        curated_voices = [v for v in all_voices if v['ShortName'] in best_voice_names]
        # Sort to match the order of our list
        curated_voices.sort(key=lambda x: best_voice_names.index(x['ShortName']))

        print("\nTop 20 Most Accurate Voices:")
        print(f"{'No.':<5} | {'Voice ID':<30} | {'Gender':<8} | {'Locale'}")
        print("-" * 75)
        
        for i, voice in enumerate(curated_voices):
            print(f"{i:<5} | {voice['ShortName']:<30} | {voice['Gender']:<8} | {voice['Locale']}")

        # 2. Get User Input
        print("\n" + "-"*75)
        try:
            choice = input(f"\nSelect a voice by number (0 to {len(curated_voices)-1}): ")
            if not choice.strip():
                print("No selection made. Defaulting to 'en-US-AvaNeural'.")
                selected_voice = "en-US-AvaNeural"
            else:
                idx = int(choice)
                selected_voice = curated_voices[idx]['ShortName']
        except (ValueError, IndexError):
            print("Invalid selection. Defaulting to 'en-US-AvaNeural'.")
            selected_voice = "en-US-AvaNeural"

        print(f"Selected Voice: {selected_voice}")

        text = input("\n[2/3] Enter the text you want to convert: ").strip()
        if not text:
            print("Error: No text provided. Exiting.")
            return

        filename = input("\n[3/3] Enter output filename (e.g., welcome.mp3) [default: output.mp3]: ").strip()
        if not filename:
            filename = "output.mp3"
        if not filename.lower().endswith(".mp3"):
            filename += ".mp3"

        # 3. Generate Audio
        print(f"\nProcessing... converting text to {filename}")
        communicate = edge_tts.Communicate(text, selected_voice)
        await communicate.save(filename)
        
        print("\n" + "="*40)
        print(f"DONE! File saved at: {os.path.abspath(filename)}")
        print("="*40)

    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(generate_audio_script())
