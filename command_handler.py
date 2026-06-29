import asyncio
import random
from spotipy import Spotify
import speech_recognition as sr
from methods import (
    get_track_uri, play_track, get_album_uri, play_album, 
    get_artist_uri, play_artist, get_user_playlists, play_playlist,
    next_track, pause_track, resume_track, play_previous_song,
    repeat_track, get_current_song, get_user_saved_tracks,
    get_user_followed_artists, change_volume, shuffle, InvalidSearchError,
    exit_application
)

def process_voice_command(command: str, presets: list, sp: Spotify) -> str:
    """
    Parses and executes the voice command synchronously (by calling asyncio.run internally)
    Returns a status message.
    """
    command = command.lower().strip()
    words = command.split()
    
    if len(words) < 1:
        return "Could not understand command."
    
    # Check presets first
    if len(words) == 1:
        for preset in presets:
            if words[0] == preset.get("preset"):
                name = preset.get("name")
                preset_type = preset.get("type")
                if not name or not preset_type:
                    continue
                    
                try:
                    if preset_type == "track":
                        uri = asyncio.run(get_track_uri(spotify=sp, name=name))
                        asyncio.run(play_track(spotify=sp, uri=uri))
                        return f"Playing track: {name}"
                    elif preset_type == "album":
                        uri = asyncio.run(get_album_uri(spotify=sp, name=name))
                        asyncio.run(play_album(spotify=sp, uri=uri))
                        return f"Playing album: {name}"
                    elif preset_type == "artist":
                        uri = asyncio.run(get_artist_uri(spotify=sp, name=name))
                        asyncio.run(play_artist(spotify=sp, uri=uri))
                        return f"Playing artist: {name}"
                    elif preset_type == "playlist":
                        playlists, playlist_ids = asyncio.run(get_user_playlists(spotify=sp))
                        for i, p_name in enumerate(playlists):
                            if name.lower() == p_name.lower():
                                asyncio.run(play_playlist(spotify=sp, playlist_id=playlist_ids[i]))
                                return f"Playing playlist: {name}"
                except Exception as e:
                    return f"Error with preset {name}: {e}"

        if words[0] == "next":
            asyncio.run(next_track(spotify=sp))
            return "Skipped to next track"
        elif words[0] == "pause":
            asyncio.run(pause_track(spotify=sp))
            return "Paused playback"
        elif words[0] == "resume":
            asyncio.run(resume_track(spotify=sp))
            return "Resumed playback"
        elif words[0] in ['back', 'previous']:
            asyncio.run(play_previous_song(spotify=sp))
            return "Playing previous track"
        elif words[0] == "repeat":
            asyncio.run(repeat_track(spotify=sp))
            return "Track on repeat"
        elif words[0] == "quit":
            return "Cannot quit from menu command."
        else:
            return "Command not recognized."
    
    # multi-word commands
    action = words[0]
    name = " ".join(words[1:])

    try:
        if action == "current" and name == "song":
            track = asyncio.run(get_current_song(spotify=sp))
            return f"Current track: {track}"
            
        elif action == 'go' and name == 'back':
            asyncio.run(play_previous_song(spotify=sp))
            return "Playing previous track"
            
        elif action == "play":
            if name == "random":
                tracks = asyncio.run(get_user_saved_tracks(spotify=sp))
                if not tracks:
                    return "No saved tracks."
                random_track = random.choice(tracks)
                uri = asyncio.run(get_track_uri(spotify=sp, name=random_track))
                asyncio.run(play_track(spotify=sp, uri=uri))
                return f"Playing track: {random_track}"
            else:
                uri = asyncio.run(get_track_uri(spotify=sp, name=name))
                asyncio.run(play_track(spotify=sp, uri=uri))
                return f"Playing track: {name}"

        elif action == "album":
            uri = asyncio.run(get_album_uri(spotify=sp, name=name))
            asyncio.run(play_album(spotify=sp, uri=uri))
            return f"Playing album: {name}"
        
        elif action == "artist":
            if name == "random":
                artists = asyncio.run(get_user_followed_artists(spotify=sp))
                if not artists:
                    return "No followed artists."
                random_artist = random.choice(artists)
                uri = asyncio.run(get_artist_uri(spotify=sp, name=random_artist))
                asyncio.run(play_artist(spotify=sp, uri=uri))
                return f"Playing artist: {random_artist}"
            else:
                uri = asyncio.run(get_artist_uri(spotify=sp, name=name))
                asyncio.run(play_artist(spotify=sp, uri=uri))
                return f"Playing artist: {name}"
        
        elif action == "playlist":
            playlists, playlist_ids = asyncio.run(get_user_playlists(spotify=sp))
            for i, p_name in enumerate(playlists):
                if name.lower() == p_name.lower():
                    asyncio.run(play_playlist(spotify=sp, playlist_id=playlist_ids[i]))
                    return f"Playing playlist: {name}"
            # Substring match
            for i, p_name in enumerate(playlists):
                if name.lower() in p_name.lower():
                    asyncio.run(play_playlist(spotify=sp, playlist_id=playlist_ids[i]))
                    return f"Playing playlist: {p_name}"
            return "Could not find playlist."

        elif action == "volume":
            t = {'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10}
            if name in t:
                volume = t[name]
                asyncio.run(change_volume(spotify=sp, volume=volume))
                return f"Volume set to {volume}"
            else:
                try:
                    volume = int(name)
                    asyncio.run(change_volume(spotify=sp, volume=volume))
                    return f"Volume set to {volume}%"
                except ValueError:
                    return "Invalid volume."
        
        elif action == "shuffle":
            asyncio.run(shuffle(spotify=sp, state=name))
            return f"Shuffle set to {name}"
            
    except InvalidSearchError:
        return f"Could not find {name}. Try again."
    except Exception as e:
        return f"Error executing command: {e}"

    return "Command not recognized."
