print("Starting Jarvis...")

from voice.listen import listen
print("listen imported")

from voice.speak import speak
print("speak imported")

from brain.llm import ask_llm
print("llm imported")

from memory.profile import load_profile, save_profile
print("memory imported")


# Load profile
profile = load_profile()

print("profile loaded:", profile)

# Startup message
speak(
    f"Hello {profile['title']}. Jarvis is online."
)

print("Entering loop...")


while True:

    print("\nWaiting for command...")

    command = listen()

    print("Heard:", command)

    if not command:
        continue

    command = command.lower().strip()

    # Exit command
    if "exit" in command:
        speak(f"Goodbye {profile['title']}")
        break

    # Change title
    if "call me" in command:

        title = command.split("call me")[-1].strip()

        if title:

            profile["title"] = title

            save_profile(profile)

            speak(
                f"Understood {title}. I will call you {title} from now on."
            )

        continue

    try:

        prompt = f"""
You are Jarvis.

You are a personal AI assistant.

Address the user as {profile['title']}.

Keep responses short and practical.

User: {command}
"""

        print("Sending to Ollama...")

        reply = ask_llm(prompt)

        print("AI Reply:", reply)

        speak(reply)

    except Exception as e:

        print("ERROR:", e)

        speak("Sorry, I encountered an error.")