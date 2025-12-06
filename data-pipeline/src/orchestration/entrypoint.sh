#!/bin/bash
set -e

# Install Python dependencies from requirements.txt if it exists
if [ -f /app/requirements.txt ]; then
    echo "Installing Python dependencies..."
    pip install --no-cache-dir -r /app/requirements.txt
fi

# Start the Prefect worker
exec prefect worker start --pool local-pool
