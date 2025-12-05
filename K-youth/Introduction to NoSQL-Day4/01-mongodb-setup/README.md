# MongoDB Setup Guide

## 📥 Installation

### Windows

1. Download MongoDB Community Server from [official website](https://www.mongodb.com/try/download/community)
2. Run the installer and follow the setup wizard
3. Choose "Complete" installation
4. Install MongoDB as a service
5. Install MongoDB Compass (GUI tool)

### macOS

```bash
# Using Homebrew
brew tap mongodb/brew
brew install mongodb-community
```

### Linux (Ubuntu)

```bash
# Import MongoDB public key
wget -qO - https://www.mongodb.org/static/pgp/server-7.0.asc | sudo apt-key add -

# Add MongoDB repository
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/7.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list

# Update and install
sudo apt-get update
sudo apt-get install -y mongodb-org
```

## 🚀 Starting MongoDB

### Windows

MongoDB should start automatically as a service. If not:

```cmd
net start MongoDB
```

### macOS/Linux

```bash
# Start MongoDB
sudo systemctl start mongod

# Enable auto-start on boot
sudo systemctl enable mongod
```

## 🔧 Basic Configuration

Default settings:

- **Host**: localhost
- **Port**: 27017
- **Database Path**: `/data/db` (Linux/Mac) or `C:\data\db` (Windows)

## ✅ Verify Installation

Run the connection test:

```bash
python connection_test.py
```

## 🎯 Next Steps

Once MongoDB is running, proceed to `02-basic-operations/` to learn CRUD operations.
