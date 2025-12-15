#!/bin/bash
LOGFILE="install.log"

log() { echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOGFILE"; }

log "Starting setup..."

check_cmd() { command -v "$1" >/dev/null 2>&1; }

sudo apt-get update -y

if check_cmd docker; then
    log "Docker installed."
else
    log "Installing Docker..."
    sudo apt-get install -y docker.io
fi

log "Installing Python libs..."
pip3 install torch torchvision pillow django

log "Done!"