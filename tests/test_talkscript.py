"""
Tests for TalkScript.
"""
import pytest
from unittest.mock import patch, MagicMock
from talkscript.main import load_commands, execute_command
import yaml
import subprocess


def test_load_commands(tmp_path):
    # Create a temporary config file
    config = {"commands": {"test": "echo 'test'"}}
    config_path = tmp_path / "config.yaml"
    with open(config_path, "w") as f:
        yaml.dump(config, f)
    
    # Test loading
    commands = load_commands(config_path)
    assert commands == {"test": "echo 'test'"}


def test_execute_command():
    with patch("subprocess.run") as mock_run:
        execute_command("echo 'test'")
        mock_run.assert_called_once_with("echo 'test'", shell=True, check=True)


def test_listen_for_command_success():
    with patch("speech_recognition.Recognizer.listen") as mock_listen, \
         patch("speech_recognition.Recognizer.recognize_google") as mock_recognize:
        mock_recognize.return_value = "test command"
        from talkscript.recognizer import listen_for_command
        
        mock_mic = MagicMock()
        result = listen_for_command(MagicMock(), mock_mic)
        assert result == "test command"


def test_listen_for_command_failure():
    with patch("speech_recognition.Recognizer.listen") as mock_listen:
        mock_listen.side_effect = Exception("Error")
        from talkscript.recognizer import listen_for_command
        
        mock_mic = MagicMock()
        result = listen_for_command(MagicMock(), mock_mic)
        assert result is None