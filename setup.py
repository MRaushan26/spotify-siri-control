import os
from setuptools import setup

APP = ['app.py']
DATA_FILES = ['settings.json']

OPTIONS = {
    'argv_emulation': False,
    'plist': {
        'LSUIElement': True,
        'CFBundleName': 'Spotify Voice',
        'CFBundleDisplayName': 'Spotify Voice',
        'CFBundleIdentifier': "com.spotifyvoice.app",
        'CFBundleVersion': "0.1.0",
        'CFBundleShortVersionString': "0.1.0",
        'NSMicrophoneUsageDescription': 'Spotify Voice Control requires microphone access to listen to your voice commands.',
        'NSAppleEventsUsageDescription': 'Spotify Voice Control requires Apple Events access to control media playback.'
    },
    'packages': ['rumps', 'spotipy', 'speech_recognition', 'pynput', 'pyaudio', 'requests'],
}

setup(
    app=APP,
    name='Spotify Voice',
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
