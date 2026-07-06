import http.server
import socketserver
import webbrowser
import threading
import time
import os
import sys

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Explicitly set the directory to serve from
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Keep CORS support for Three.js module loading
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

def open_browser():
    # Wait a moment for the server to start
    time.sleep(1.5)
    print(f"Opening browser at http://localhost:{PORT}")
    webbrowser.open(f"http://localhost:{PORT}")

if __name__ == "__main__":
    # Ensure we are serving from the correct directory
    os.chdir(DIRECTORY)

    # Use a thread-safe way to handle port busy errors and serve
    try:
        # Re-use socket option to avoid "Address already in use" on rapid restarts
        socketserver.TCPServer.allow_reuse_address = True
        with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
            print(f"Physics Lab Simulator serving at http://localhost:{PORT}")
            print("Press Ctrl+C to stop the server.")

            # Open the browser in a separate thread
            threading.Thread(target=open_browser, daemon=True).start()

            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("\nStopping server...")
                httpd.server_close()
                sys.exit(0)
    except OSError as e:
        if e.errno == 98 or e.errno == 48: # Linux/macOS port in use
            print(f"Error: Port {PORT} is already in use.")
        else:
            print(f"An error occurred: {e}")
        sys.exit(1)
