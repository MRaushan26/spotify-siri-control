# Spotify Voice Control 2.0 (macOS Menu Bar)

A professional, native macOS Menu Bar application that allows you to control Spotify using natural voice commands.

## Features

- **Natural Language Parsing**: Say "play Believer", "album Discovery", "artist Daft Punk", etc.
- **Global Shortcuts**: Trigger voice commands instantly from anywhere (`Cmd+Option+S` by default).
- **Native macOS Integration**: Runs silently in the menu bar, without a Dock icon, and uses native macOS notifications to show feedback.
- **Spotify Remote**: Play, pause, skip, go back, change volume, shuffle, and more.

## Installation

### Prerequisites
- macOS 10.13+
- Python 3.10+
- A Spotify Premium account

### Setup
1. Clone this repository:
   ```bash
   git clone https://github.com/MRaushan26/spotify-siri-control.git
   cd spotify-siri-control
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your Spotify API credentials. Create an app in the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/applications) and add `http://127.0.0.1:8888/callback` or `http://localhost:8888/callback` as a Redirect URI.

4. Create a `.env` file in the project directory:
   ```
   SPOTIFY_CLIENT_ID=your_client_id
   SPOTIFY_CLIENT_SECRET=your_client_secret
   ```

### Building the macOS `.app`
You can package the application into a standard double-clickable macOS `.app` bundle that runs cleanly in the menu bar without cluttering your Dock.

```bash
python setup.py py2app -A
```
The application will be built into the `dist/` folder. You can drag `Spotify Voice.app` to your Applications folder or launch it directly from there.

## Usage

1. Launch the app (`python app.py` or double-click the `.app` bundle). A microphone icon (🎙) will appear in your Menu Bar.
2. Click the menu icon and select **Listen for Command**, or press the global shortcut (`Cmd+Option+S` by default).
3. Speak a command such as:
   - "Play my favourites"
   - "Next track"
   - "Volume 50"

