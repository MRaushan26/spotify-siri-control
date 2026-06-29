import sys
import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import orjson
import dotenv
from command_handler import process_voice_command

def main():
    if len(sys.argv) < 2:
        print("Usage: python siri_integration.py <command>")
        sys.exit(1)
        
    command = " ".join(sys.argv[1:])
    
    env_path = os.path.expanduser("~/.spotify-voice-control/.env")
    if os.path.exists(env_path):
        dotenv.load_dotenv(env_path)
    else:
        dotenv.load_dotenv()
        
    try:
        with open('settings.json') as f:
            settings = orjson.loads(f.read())
            presets = settings.get("presets", [])
    except Exception:
        presets = []

    scope = "ugc-image-upload, user-read-playback-state, user-modify-playback-state, user-follow-modify, user-read-private, user-follow-read, user-library-modify, user-library-read, streaming, user-read-playback-position, app-remote-control, user-read-email, user-read-currently-playing, user-read-recently-played, playlist-modify-private, playlist-read-collaborative, playlist-read-private, user-top-read, playlist-modify-public"
    
    sp = spotipy.Spotify(
        auth_manager=SpotifyOAuth(
            scope=scope, 
            client_id=os.getenv("SPOTIFY_CLIENT_ID"), 
            client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"), 
            redirect_uri="http://localhost:8888/callback"
        ), 
        requests_timeout=300
    )
    
    result = process_voice_command(command, presets, sp)
    print(result)

if __name__ == "__main__":
    main()
