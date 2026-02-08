#!/usr/bin/env python3
"""
Simple Web Server for QR Smart Ordering
A lightweight server that doesn't hang or timeout
"""

from flask import Flask, render_template, jsonify
import socket

app = Flask(__name__, template_folder='templates')

def get_local_ip():
    """Get local IP"""
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        if local_ip.startswith('127.'):
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
        return local_ip
    except:
        return "localhost"

@app.route('/')
def home():
    """Home page"""
    try:
        local_ip = get_local_ip()
        return render_template('menu.html')
    except Exception as e:
        print(f"Error: {e}")
        return f"<h1>🎯 Smart Ordering System</h1><p>Welcome! Error: {str(e)}</p>"

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok", "message": "Server is running"}), 200

@app.route('/api/menu')
def get_menu():
    """API endpoint for menu items"""
    try:
        from src.database.db_manager import Database
        db = Database()
        db.initialize_database()
        items = db.get_all_menu_items()
        
        categories = {}
        for item in items:
            cat = item.get('category', 'Other')
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(item)
        
        return jsonify({
            "status": "success",
            "categories": categories,
            "total_items": len(items)
        }), 200
    except Exception as e:
        print(f"Error getting menu: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    local_ip = get_local_ip()
    print("\n" + "="*60)
    print("SMART ORDERING SYSTEM - WEB SERVER")
    print("="*60)
    print(f"\n[OK] Server Starting...")
    print(f"[IP] Local IP: {local_ip}")
    print(f"[URLs] Access at:")
    print(f"   - http://localhost:5000")
    print(f"   - http://{local_ip}:5000")
    print(f"\n[INFO] Scan QR code or visit above URLs")
    print(f"[INFO] Press Ctrl+C to stop the server")
    print("="*60 + "\n")
    
    # Run on 0.0.0.0 to allow external connections
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
