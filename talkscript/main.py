"""
TalkScript: Execute local scripts via voice commands.
"""
import yaml
import subprocess
import os
from pathlib import Path
from .recognizer import listen_for_command
import speech_recognition as sr


def load_commands(config_path="config.yaml"):
    """Load command mappings from YAML file."""
    with open(config_path, "r") as f:
        return yaml.safe_load(f)["commands"]


def execute_command(command):
    """Execute a shell command."""
    try:
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {e}")


def main():
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    
    # Load commands
    config_path = str(Path(__file__).parent / "config.yaml")
    commands = load_commands(config_path)
    
    print("TalkScript is running. Say a command!")
    while True:
        command_text = listen_for_command(recognizer, microphone)
        if command_text in commands:
            print(f"Executing: {commands[command_text]}")
            execute_command(commands[command_text])
        elif command_text == "exit":
            print("Goodbye!")
            break
        else:
            print("Command not recognized.")


if __name__ == "__main__":
    main()