import pyttsx3

# Initialize the speaker
engine = pyttsx3.init()

# Make the voice sound more robotic (optional)
engine.setProperty('rate', 150)    # Speed (higher = faster)
engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)

print("🤖 Robo Speaker Ready! (Type 'quit' to exit)")

while True:
    text = input("\nYou: ")
    
    if text.lower() in ['quit', 'exit', 'bye']:
        engine.say("Goodbye! Shutting down.")
        engine.runAndWait()
        print("🤖 Robo Speaker turned off.")
        break
    
    # Make it speak
    engine.say(text)
    engine.runAndWait()