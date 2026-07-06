import http.server
import socketserver
import os
import sys

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Allow CORS
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

if __name__ == "__main__":
    # Ensure we are serving from the script's directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    Handler = MyHandler

    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print(f"Serving at port {PORT}")
            print("To access the simulator, go to http://localhost:8000")
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 98:
            print(f"Error: Port {PORT} is already in use.")
            print("Try killing the existing process or use a different port.")
        else:
            print(f"An error occurred: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nStopping server...")
        sys.exit(0)
