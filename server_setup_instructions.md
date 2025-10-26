# Server Setup Instructions for Authentication

This document outlines the necessary changes and additions to your external authentication server to support the updated client-side authentication logic, which now includes username, password, and an encryption key.

## 1. Update the `/login` Endpoint

Your server's `/login` endpoint must be modified to accept and validate the `encryption_key` in addition to the `username` and `password`.

**Expected Request Format (POST /login):**

The client will send a JSON payload similar to this:

```json
{
    "username": "user_provided_username",
    "password": "user_provided_password",
    "encryption_key": "client_encryption_key"
}
```

**Server-Side Logic Changes:**

1.  **Receive Data:** Parse the incoming JSON request to extract `username`, `password`, and `encryption_key`.
2.  **Validate Credentials:**
    *   Verify the `username` and `password` against your user database or authentication system.
    *   **Crucially, verify the `encryption_key` against a pre-defined master encryption key stored securely on your server.** This key should match the content of the `encryption_key.txt` file used by the client.
3.  **Respond:**
    *   If all three (username, password, and encryption key) are valid, respond with a JSON object indicating success:
        ```json
        {"success": true}
        ```
        And an HTTP status code of `200 OK`.
    *   If any of the credentials (username, password, or encryption key) are invalid, respond with a JSON object indicating failure and an appropriate error message:
        ```json
        {"success": false, "error": "Invalid credentials"}
        ```
        And an HTTP status code of `401 Unauthorized`.

**Example Python Flask Server Snippet (Conceptual):**

```python
from flask import Flask, request, jsonify

app = Flask(__name__)

# --- IMPORTANT: Replace with your actual secure storage and validation logic ---
# This is a placeholder for demonstration.
# In a real application, fetch these securely from a database or environment variables.
VALID_USERS = {
    "testuser": "testpass"
}
MASTER_SERVER_ENCRYPTION_KEY = "your_secure_master_key_here" # This should match client's encryption_key.txt
# -----------------------------------------------------------------------------

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    encryption_key = data.get('encryption_key')

    if not username or not password or not encryption_key:
        return jsonify({"success": False, "error": "Missing username, password, or encryption key"}), 400

    # Validate username and password
    if VALID_USERS.get(username) != password:
        return jsonify({"success": False, "error": "Invalid username or password"}), 401

    # Validate encryption key
    if encryption_key != MASTER_SERVER_ENCRYPTION_KEY:
        return jsonify({"success": False, "error": "Invalid encryption key"}), 401

    return jsonify({"success": True}), 200

# You would also need to run this Flask app, e.g.,
# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000)
```

## 2. Ensure Server Accessibility

*   **Network Configuration:** Make sure your server is accessible from where the client application is running. This might involve configuring firewalls, port forwarding, or ensuring the server is deployed to a public IP address if the client is external.
*   **`config.ini` `server_url`:** Double-check that the `server_url` in your client's `config.ini` file points to the correct address and port of your external authentication server.

By implementing these changes, your external server will be able to fully authenticate client requests, including the encryption key, providing an additional layer of security for your application.