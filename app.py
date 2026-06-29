import os
import rumps
import threading
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import speech_recognition as sr
import pynput
import subprocess
import orjson
import dotenv

from src.initialize_speech import initialize_voice
from command_handler import process_voice_command


def notify(title, subtitle, message):
    # Escape quotes
    t = title.replace('"', '\\"')
    s = subtitle.replace('"', '\\"')
    m = message.replace('"', '\\"')
    script = f'display notification "{m}" with title "{t}" subtitle "{s}"'
    subprocess.run(["osascript", "-e", script])


class SpotifyVoiceApp(rumps.App):
    def __init__(self):
        super(SpotifyVoiceApp, self).__init__("🎙")
        
        env_path = os.path.expanduser("~/.spotify-voice-control/.env")
        if os.path.exists(env_path):
            dotenv.load_dotenv(env_path)
        else:
            dotenv.load_dotenv()
        
        try:
            with open('settings.json') as f:
                self.settings = orjson.loads(f.read())
                self.presets = self.settings.get("presets", [])
        except Exception:
            self.presets = []

        scope = "ugc-image-upload, user-read-playback-state, user-modify-playback-state, user-follow-modify, user-read-private, user-follow-read, user-library-modify, user-library-read, streaming, user-read-playback-position, app-remote-control, user-read-email, user-read-currently-playing, user-read-recently-played, playlist-modify-private, playlist-read-collaborative, playlist-read-private, user-top-read, playlist-modify-public"
        
        self.sp = spotipy.Spotify(
            auth_manager=SpotifyOAuth(
                scope=scope, 
                client_id=os.getenv("SPOTIFY_CLIENT_ID"), 
                client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"), 
                redirect_uri="http://localhost:8888/callback"
            ), 
            requests_timeout=300
        )
        
        self.recognizer = sr.Recognizer()
        
        # State
        self.is_listening = False
        self.listen_lock = threading.Lock()
        
        # Menu
        self.menu = [
            rumps.MenuItem("Listen for Command", callback=self.on_listen_clicked),
            rumps.separator,
            rumps.MenuItem("Quit", callback=rumps.quit_application)
        ]
        
        # Global hotkey thread
        self.hotkey_listener = pynput.keyboard.GlobalHotKeys({
            '<cmd>+<alt>+s': self.on_global_hotkey
        })
        self.hotkey_listener.start()

    def on_global_hotkey(self):
        self.on_listen_clicked(None)

    def on_listen_clicked(self, _):
        # Prevent multiple overlapping listens
        with self.listen_lock:
            if self.is_listening:
                return
            self.is_listening = True
        
        threading.Thread(target=self.listen_and_process, daemon=True).start()

    def listen_and_process(self):
        try:
            notify("Spotify Voice", "Listening...", "Speak your command now.")
            
            # Using microphone
            try:
                with sr.Microphone() as source:
                    self.recognizer.adjust_for_ambient_noise(source)
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                notify("Spotify Voice", "Timeout", "No speech detected.")
                return
            except Exception as e:
                notify("Spotify Voice", "Error", f"Microphone error: {e}")
                return

            try:
                command = self.recognizer.recognize_google(audio).lower()
                notify("Spotify Voice", "Processing", f"Heard: '{command}'")
            except sr.UnknownValueError:
                notify("Spotify Voice", "Error", "Could not understand audio.")
                return
            except sr.RequestError as e:
                notify("Spotify Voice", "Error", f"Speech recognition API error.")
                return
                
            # Process command
            result = process_voice_command(command, self.presets, self.sp)
            notify("Spotify Voice", "Result", result)
            
        finally:
            with self.listen_lock:
                self.is_listening = False

if __name__ == "__main__":
    app = SpotifyVoiceApp()
    app.run()
