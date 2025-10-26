import configparser
import os
import subprocess
import threading
import requests
import webbrowser
from flask import Flask, request, jsonify, render_template

# Initialize Flask app
app = Flask(__name__, static_folder='static', template_folder='templates')
server_port = 5000 # You can change this port if needed

# Global instance to hold configuration and encryption key
# This will be initialized once the Flask server starts
class AppConfig:
    def __init__(self):
        self.config_file = "config.ini"
        self.config = configparser.ConfigParser()
        self.server_url = 'http://localhost:5000/' # Default, will be updated from config
        self.master_encryption_key = "aBcD123!@#$eFgH456%^&*iJkL789()_+-=qWeRtYuiOpAsDfGhJkLzXcVbNmQWERTYUIOPASDFGHJKLZXCVBNM1234567890!@#$%^&*()"
        self.load_config()
        self.load_encryption_key()

    def load_config(self):
        if os.path.exists(self.config_file):
            self.config.read(self.config_file)
        if "Settings" not in self.config:
            self.config["Settings"] = {}
        self.server_url = self.config.get('Settings', 'server_url', fallback='http://localhost:5000/')

    def load_encryption_key(self):
        encryption_key_file = "encryption_key.txt"
        if os.path.exists(encryption_key_file):
            with open(encryption_key_file, "r") as f:
                self.master_encryption_key = f.read().strip()

    def save_config(self, install_path, mod_path, encryption_key):
        self.config["Settings"]["install_path"] = install_path
        self.config["Settings"]["mod_path"] = mod_path
        # Update the master_encryption_key and save it to its dedicated file
        self.master_encryption_key = encryption_key
        with open("encryption_key.txt", "w") as f:
            f.write(encryption_key)
        # Also save to config.ini for consistency, though encryption_key.txt is the source of truth
        self.config["Settings"]["encryption_key"] = encryption_key
        with open(self.config_file, "w") as configfile:
            self.config.write(configfile)

app_config = AppConfig()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/launcher')
def launcher():
    return render_template('launcher.html',
                           install_path=app_config.config.get("Settings", "install_path", fallback=""),
                           mod_path=app_config.config.get("Settings", "mod_path", fallback=""),
                           encryption_key=app_config.master_encryption_key) # Use the master key directly

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # For now, a simple check. In a real app, this would involve proper authentication.
    if username and password:
        return jsonify({"success": True, "message": "Login successful!"})
    return jsonify({"success": False, "error": "Invalid credentials"}), 401

@app.route('/api/save_settings', methods=['POST'])
def api_save_settings():
    data = request.get_json()
    install_path = data.get('install_path')
    mod_path = data.get('mod_path')
    encryption_key = data.get('encryption_key') # Now expected from the frontend
    
    app_config.save_config(install_path, mod_path, encryption_key)
    return jsonify({"success": True, "message": "Settings saved successfully!"})

@app.route('/api/start_game', methods=['POST'])
def api_start_game():
    install_path = request.get_json().get('install_path')
    if not install_path:
        return jsonify({"error": "BeamNG.drive install location not provided."}), 400

    game_exe_path = os.path.join(install_path, "BeamNG.drive.exe")

    if not os.path.exists(game_exe_path):
        return jsonify({"error": f"BeamNG.drive.exe not found at: {game_exe_path}"}), 404

    try:
        subprocess.Popen([game_exe_path])
        return jsonify({"success": True, "message": "BeamNG.drive started successfully."})
    except Exception as e:
        return jsonify({"error": f"Failed to launch game: {e}"}), 500

@app.route('/api/download_mod', methods=['POST'])
def api_download_mod():
    data = request.get_json()
    mod_url = data.get('url')
    destination_folder = data.get('destination')
    username = data.get('username')
    password = data.get('password')

    received_encryption_key = data.get('encryption_key') # Now expected from the frontend
    username = data.get('username')
    password = data.get('password')

    if not mod_url or not destination_folder or not received_encryption_key:
        return jsonify({"error": "Missing URL, destination, or encryption key"}), 400

    if received_encryption_key != app_config.master_encryption_key:
        return jsonify({"error": "Invalid encryption key"}), 401

    os.makedirs(destination_folder, exist_ok=True)

    try:
        response = requests.get(mod_url, stream=True)
        response.raise_for_status() # Raise an exception for HTTP errors

        filename = os.path.basename(mod_url)
        if not filename or "." not in filename:
            filename = "downloaded_mod.zip"

        file_path = os.path.join(destination_folder, filename)

        with open(file_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        return jsonify({"message": f"Mod '{filename}' downloaded successfully to {destination_folder}"}), 200
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to download mod from URL: {e}"}), 500
    except Exception as e:
        return jsonify({"error": f"An unexpected error occurred during mod download: {e}"}), 500

def start_flask_server():
    try:
        app.run(port=server_port, debug=False, use_reloader=False)
    except Exception as e:
        print(f"Flask server failed to start: {e}")

def main():
    # Start the Flask server in a separate thread
    server_thread = threading.Thread(target=start_flask_server, daemon=True)
    server_thread.start()

    # The browser will be opened by start.bat
    # webbrowser.open_new_tab(f"http://127.0.0.1:{server_port}/")

if __name__ == "__main__":
    main()