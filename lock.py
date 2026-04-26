from flask import Flask, request, jsonify
from flask_cors import CORS
from cryptography.fernet import Fernet
import os

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}}) # 🔥 FULL ACCESS

# --- PASSWORD SYSTEM ---
CORRECT_USERNAME = "admin"
CORRECT_PASSWORD = "123456"

# --- ENCRYPTION KEY ---
if not os.path.exists("secret.key"):
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
else:
    with open("secret.key", "rb") as key_file:
        key = key_file.read()

cipher = Fernet(key)

# --- API ROUTES ---
@app.route('/encrypt', methods=['POST'])
def encrypt():
    try:
        data = request.json
        text = data.get('text', '')
        encrypted = cipher.encrypt(text.encode())
        return jsonify({"result": encrypted.decode()})
    except:
        return jsonify({"error": "❌ ERROR"}), 400

@app.route('/decrypt', methods=['POST'])
def decrypt():
    try:
        data = request.json
        text = data.get('text', '')
        username = data.get('username', '')
        password = data.get('password', '')

        # CHECK PASSWORD FIRST
        if username != CORRECT_USERNAME or password != CORRECT_PASSWORD:
            return jsonify({"error": "❌ ACCESS DENIED! Wrong Login."}), 403

        if not text.strip():
            return jsonify({"error": "❌ NO CODE ENTERED!"}), 400

        decrypted = cipher.decrypt(text.encode())
        return jsonify({"result": decrypted.decode()})
        
    except Exception as e:
        return jsonify({"error": "❌ INVALID CODE!"}), 400

# --- RUN SERVER ---
if __name__ == "__main__":
    print("""
███████╗███████╗██████╗ ██╗   ██╗███████╗██████╗ 
██╔════╝██╔════╝██╔══██╗██║   ██║██╔════╝██╔══██╗
███████╗█████╗  ██████╔╝██║   ██║█████╗  ██████╔╝
╚════██║██╔══╝  ██╔══██╗╚██╗ ██╔╝██╔══╝  ██╔══██╗
███████║███████╗██║  ██║ ╚████╔╝ ███████║██║  ██║
╚══════╝╚══════╝╚═╝  ⚡ 🔐 ONLINE & SECURE 🔐 ⚡
    """)
    print("[+] SERVER ACTIVE: http://127.0.0.1:5000")
    print("[+] MODE: ULTRA FAST RESPONSE")
    app.run(port=5000, debug=False, threaded=True)