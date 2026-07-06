#!/bin/bash

# Kill any existing server on port 8080 (optional but helpful)
fuser -k 8080/tcp 2>/dev/null || true

echo "Starting Local Physics Lab Server..."
echo "The browser will open automatically at http://localhost:8080"

# Start the python server
# Since the server script now handles browser opening and background threading internally,
# we can just run it directly.
python3 server.py
