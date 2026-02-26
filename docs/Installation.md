# Installation Guide

This guide covers installing the prerequisites needed to run the Plan My Plate API.

## Table of Contents
- [Windows (WSL2)](#windows-wsl2)
- [macOS](#macos)
- [Linux](#linux)

---

## Windows (WSL2)

### 1. Install WSL2

Open PowerShell as Administrator and run:

```powershell
wsl --install
```

Reboot when prompted, then open Ubuntu from the Start menu.

### 2. Install Docker Desktop

1. Download [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop)
2. Install and enable WSL2 integration
3. In Docker Desktop settings:
   - Go to **Resources** → **WSL Integration**
   - Enable integration with your Ubuntu distribution

Verify in WSL:
```bash
docker --version
docker compose version
```

### 3. Install Python 3.12

Inside your WSL Ubuntu terminal:

```bash
sudo apt update
sudo apt install -y python3.12 python3.12-venv python3-pip python3-full
```

Verify installation:
```bash
python3.12 --version
```

### 4. Install Git (if not already installed)

```bash
sudo apt install -y git
```

---

## macOS

### 1. Install Homebrew

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2. Install Python 3.12

```bash
brew install python@3.12
```

### 3. Install Docker Desktop

Download and install [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop)

### 4. Install Git

```bash
brew install git
```

---

## Linux (Ubuntu/Debian)

### 1. Install Python 3.12

```bash
sudo apt update
sudo apt install -y python3.12 python3.12-venv python3-pip python3-full
```

### 2. Install Docker

```bash
# Add Docker's official GPG key
sudo apt install -y ca-certificates curl gnupg
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg

# Add repository
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Install Docker
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Add your user to docker group
sudo usermod -aG docker $USER
newgrp docker
```

### 3. Install Git

```bash
sudo apt install -y git
```

---

## Verify Installation

Run these commands to verify everything is installed correctly:

```bash
python3.12 --version    # Should show Python 3.12.x
docker --version        # Should show Docker version
docker compose version  # Should show Docker Compose version
git --version          # Should show Git version
```

## Next Steps

Once all prerequisites are installed, proceed to the [Setup Guide](Setup.md).
