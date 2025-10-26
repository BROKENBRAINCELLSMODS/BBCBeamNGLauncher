async function saveSettings() {
    const installPath = document.getElementById('install_path').value;
    const modPath = document.getElementById('mod_path').value;
    const encryptionKey = document.getElementById('encryption_key').value;
    const settingsMessage = document.getElementById('settings-message');

    try {
        const response = await fetch('/api/save_settings', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ install_path: installPath, mod_path: modPath, encryption_key: encryptionKey }),
        });

        const data = await response.json();
        if (response.ok && data.success) {
            settingsMessage.textContent = data.message;
            settingsMessage.style.color = 'green';
        } else {
            settingsMessage.textContent = data.error || 'Failed to save settings.';
            settingsMessage.style.color = 'red';
        }
    } catch (error) {
        console.error('Error saving settings:', error);
        settingsMessage.textContent = 'An unexpected error occurred.';
        settingsMessage.style.color = 'red';
    }
}

async function startGame() {
    const installPath = document.getElementById('install_path').value;
    const startGameMessage = document.getElementById('start-game-message');

    try {
        const response = await fetch('/api/start_game', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ install_path: installPath }),
        });

        const data = await response.json();
        if (response.ok && data.success) {
            startGameMessage.textContent = data.message;
            startGameMessage.style.color = 'green';
        } else {
            startGameMessage.textContent = data.error || 'Failed to start game.';
            startGameMessage.style.color = 'red';
        }
    } catch (error) {
        console.error('Error starting game:', error);
        startGameMessage.textContent = 'An unexpected error occurred.';
        startGameMessage.style.color = 'red';
    }
}

async function downloadMod() {
    const modUrl = document.getElementById('mod_url').value;
    const modPath = document.getElementById('mod_path').value;
    const encryptionKey = document.getElementById('encryption_key').value;
    const downloadModMessage = document.getElementById('download-mod-message');

    // For now, we'll use placeholder username/password. In a real app, these would come from session/storage.
    const username = "user";
    const password = "password";

    try {
        const response = await fetch('/api/download_mod', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url: modUrl, destination: modPath, encryption_key: encryptionKey, username: username, password: password }),
        });

        const data = await response.json();
        if (response.ok && data.message) {
            downloadModMessage.textContent = data.message;
            downloadModMessage.style.color = 'green';
        } else {
            downloadModMessage.textContent = data.error || 'Failed to download mod.';
            downloadModMessage.style.color = 'red';
        }
    } catch (error) {
        console.error('Error downloading mod:', error);
        downloadModMessage.textContent = 'An unexpected error occurred.';
        downloadModMessage.style.color = 'red';
    }
}

// Placeholder functions for browse buttons (Tkinter's filedialog cannot be directly called from Flask)
function browseInstallLocation() {
    alert("Browse functionality for install location is not yet implemented in the web UI. Please manually enter the path.");
}

function browseModLocation() {
    alert("Browse functionality for mod location is not yet implemented in the web UI. Please manually enter the path.");
}