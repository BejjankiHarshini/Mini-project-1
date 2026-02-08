#!/usr/bin/env python3
"""Run web server without reloader"""

from web_server import app

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
