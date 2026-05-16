# TalkScript

**TalkScript** is a lightweight, open-source tool that allows you to execute local scripts or commands via voice input. Inspired by a [request on r/SomebodyMakeThis](https://www.reddit.com/r/SomebodyMakeThis/comments/1eibqt9/somebody_make_talkscript_the_simple_ai_app_to_run/).

## Features
- **Voice-to-Command:** Convert speech to text and map it to predefined scripts.
- **Local Execution:** No cloud dependency; runs entirely on your machine.
- **Extensible:** Add custom commands via `config.yaml`.
- **Offline Support:** Optional integration with Whisper for offline speech recognition.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/femirins/talkscript.git
   cd talkscript
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure commands in `talkscript/config.yaml`.

## Usage
Run the tool:
```bash
python -m talkscript
```
Say a command (e.g., "run backup") to execute the mapped script.

## Example `config.yaml`
```yaml
commands:
  "run backup": "python /path/to/backup.py"
  "shutdown server": "sudo shutdown now"
  "list files": "ls -l"
```

## Technical Architecture
- **Speech Recognition:** Uses `speech_recognition` (Google Speech API by default; Whisper optional).
- **Command Mapping:** YAML-based configuration for flexibility.
- **Execution:** `subprocess` for running shell commands.

## Limitations
- Requires an internet connection for Google Speech API (offline Whisper support planned).
- Limited to predefined commands (NLP expansion planned).

## License
MIT