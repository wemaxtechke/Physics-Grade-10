#!/bin/bash

# Kill any existing server on port 8000
fuser -k 8000/tcp 2>/dev/null || true

# Start the python server in the background
python3 server.py > server_launch.log 2>&1 &

# Wait a moment for server to start
sleep 2

# Open the browser
# We try several commands depending on the OS
if command -v xdg-open > /dev/null; then
    xdg-open http://localhost:8000
elif command -v open > /dev/null; then
    open http://localhost:8000
elif command -v start > /dev/null; then
    start http://localhost:8000
else
    echo "Could not detect a way to open the browser automatically."
    echo "Please open http://localhost:8000 in your browser."
fi

echo "Simulator is running at http://localhost:8000"
echo "Press Ctrl+C to stop this script and the server."

# Keep script running to catch Ctrl+C and kill server
trap "kill %1; exit" INT
wait
