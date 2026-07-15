# 🔍 Port Inspector

A powerful cross-platform command-line tool to identify and manage services running on specific ports. Perfect for resolving port conflicts and understanding what's running on your system.

## ✨ Features

- 🔎 **Quick Discovery**: Instantly find all services using a specific port
- 🖥️ **Cross-Platform**: Works on Windows, macOS, and Linux
- 📊 **Detailed Information**: Shows process names, PIDs, users, memory usage, and more
- ⚡ **Service Management**: Kill individual or all services on a port
- 🎨 **Interactive Mode**: Choose which service to terminate with an intuitive interface
- 📝 **JSON Output**: Perfect for scripting and automation
- 🔒 **Safe Operations**: Confirms before killing processes
- 🎯 **Force Kill Option**: Terminate stubborn processes when needed

## 📋 Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Command Options](#command-options)
- [Examples](#examples)
- [Output Formats](#output-formats)
- [Requirements](#requirements)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## 🚀 Installation

### Method 1: Quick Install (Linux/macOS)

```bash
# Clone or download the script
curl -O https://raw.githubusercontent.com/lowryel/PortInspector/port_inspector.py

# Make executable and install
chmod +x port_inspector.py
./port_inspector.py 8080  # Test it works
```

### Method 2: Using Setup Script

```bash
# Download setup script
curl -O https://raw.githubusercontent.com/lowryel/PortInspector/setup.sh

# Make executable and run
chmod +x setup.sh
./setup.sh
```

### Method 3: Manual Installation

```bash
# 1. Create bin directory
mkdir -p ~/.local/bin

# 2. Copy script
cp port_inspector.py ~/.local/bin/port-inspector
chmod +x ~/.local/bin/port-inspector

# 3. Add to PATH (add to ~/.bashrc or ~/.zshrc)
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc

# 4. Create alias (optional)
echo "alias pi='port-inspector'" >> ~/.bashrc
source ~/.bashrc
```

### Method 4: Using pip

```bash
# Install directly
pip install port-inspector

# Or install for current user only
pip install --user port-inspector
```

### Method 5: Windows Installation

```batch
# Using Command Prompt or PowerShell
python port_inspector.py 8080

# Or install as a command
copy port_inspector.py %USERPROFILE%\bin\
setx PATH "%PATH%;%USERPROFILE%\bin"
```

## 🎯 Quick Start

Find services using port 8080:

```bash
port-inspector 8080
```

Or use the shortcut alias:

```bash
pi 8080
```

## 📖 Usage

### Basic Usage

```bash
port-inspector <port> [options]
```

### Command Options

| Option | Description |
|--------|-------------|

| `--kill` | Kill the first service found on the port |
| `--kill-all` | Kill all services found on the port |
| `--force`, `-f` | Force kill (use with --kill or --kill-all) |
| `--details`, `-d` | Show detailed information about services |
| `--json`, `-j` | Output in JSON format |
| `--interactive`, `-i` | Interactive mode - choose which service to kill |
| `--help`, `-h` | Show help message and exit |

## 💡 Examples

### Basic Search

```bash
# Find services on port 3000
port-inspector 3000

# Output:
# 🔍 Found 2 service(s) using this port:
# ------------------------------------------------------------
# 
# 📋 Service #1:
#   Name: node
#   PID: 12345
#   User: john
#   Connection: 0.0.0.0:3000->(LISTEN)
# 
# 📋 Service #2:
#   Name: chrome
#   PID: 67890
#   User: john
#   Connection: 127.0.0.1:3000->(ESTABLISHED)
```

### Kill a Service

```bash
# Kill the first service on port 8080
port-inspector 8080 --kill

# Force kill all services on port 8080
port-inspector 8080 --kill-all --force
```

### Detailed Information

```bash
# Get detailed information
port-inspector 8080 --details

# Output includes:
# - Full command path
# - CPU usage
# - Memory usage
# - Running time
# - User information
```

### Interactive Mode

```bash
# Interactive session
port-inspector 8080 --interactive

# You'll see:
# 📋 Service options:
#   1. Kill a specific service
#   2. Kill all services
#   3. Get detailed info for a service
#   0. Exit
# 
# Enter choice: 1
#   [1] PID: 12345 - node
#   [2] PID: 67890 - chrome
# Enter service number to kill: 1
# ✅ Service with PID 12345 terminated successfully
```

### JSON Output for Scripting

```bash
# Get JSON output
port-inspector 8080 --json

# Example output:
# [
#   {
#     "name": "node",
#     "pid": 12345,
#     "user": "john",
#     "connection": "0.0.0.0:3000->(LISTEN)"
#   }
# ]
```

### Advanced Examples

```bash
# Find and kill a service on port 5432 (PostgreSQL default)
port-inspector 5432 --kill --force

# Get detailed info for services on port 27017 (MongoDB default)
port-inspector 27017 --details

# Interactive management of multiple services on port 8080
port-inspector 8080 --interactive --details
```

## 📊 Output Formats

### Standard Output

- Clear, color-coded display (auto-detected)
- Shows service name, PID, user, and connection details
- Easy to read format

### Detailed Output

- All standard information plus:
  - Full command path
  - CPU and memory usage
  - Process runtime
  - Additional system-specific details

### JSON Output

- Machine-readable format
- Ideal for scripts and automation
- Valid JSON with proper escaping

## 🔧 Requirements

- **Python 3.6+**
- **Operating System**: Windows 7+, macOS 10.12+, or Linux
- **No external Python packages required!**

### System Dependencies

| OS | Required Tools |
|----|----------------|

| Linux | `lsof` (usually pre-installed) |
| macOS | `lsof` (pre-installed) |
| Windows | `netstat`, `tasklist` (built-in) |

## 🛠️ Troubleshooting

### Common Issues

#### Permission Denied

```bash
# Make script executable
chmod +x port_inspector.py

# Or run with python
python3 port_inspector.py 8080
```

#### Command Not Found

```bash
# Use full path
~/.local/bin/port-inspector 8080

# Or add to PATH
export PATH="$HOME/.local/bin:$PATH"
```

#### No Services Found

```bash
# Try with sudo (Linux/macOS)
sudo port-inspector 8080

# Windows: Run as Administrator
```

#### lsof Not Found

```bash
# Ubuntu/Debian
sudo apt-get install lsof

# macOS (with Homebrew)
brew install lsof

# CentOS/RHEL
sudo yum install lsof
```

### Quick Fix Guide

| Problem | Solution |
|---------|----------|

| Permission denied | `chmod +x script.py` or use `python script.py` |
| Command not found | Use full path or add to PATH |
| No results | Run with `sudo` or as Administrator |
| Python not found | Install Python 3 from python.org |
| Windows path issues | Use `python port_inspector.py` directly |

## 🔒 Security Notes

- The tool only provides information about processes; it doesn't modify system files
- Killing processes requires appropriate permissions
- Force kill (`--force`) should be used cautiously
- Always verify you're terminating the correct process

## 📝 Tips & Tricks

### Aliases for Common Operations

```bash
# Add to ~/.bashrc or ~/.zshrc
alias kill-port='port-inspector --kill'
alias kill-port-force='port-inspector --kill --force'
alias show-port='port-inspector --details'

# Usage
kill-port 8080
kill-port-force 8080
show-port 8080
```

### Scripting Examples

```bash
#!/bin/bash
# Check if port is free before starting service

PORT=8080
if port-inspector $PORT --json | grep -q "\[\]"; then
    echo "Port $PORT is free, starting service..."
    # Start your service here
else
    echo "Port $PORT is in use!"
    port-inspector $PORT
fi
```

### Integration with Other Tools

```bash
# Pipe to grep for filtering
port-inspector 8080 | grep "node"

# Use with watch for monitoring
watch -n 5 port-inspector 8080

# Combine with jq for JSON processing
port-inspector 8080 --json | jq '.[].name'
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch
3. Add your improvements
4. Submit a pull request

### Development Setup

```bash
# Clone the repo
git clone https://github.com/lowryel/PortInspector.git
cd PortInspector

# Install in development mode
pip install -e .

# Run tests
python -m pytest tests/
```

### Areas for Improvement

- [ ] Add GUI wrapper
- [ ] Support for Docker containers
- [ ] Port scanning ranges
- [ ] Historical tracking
- [ ] Network interface filtering
- [ ] Service dependency checking
- [ ] Auto-kill with conditions

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details

## 🙏 Acknowledgments

- Built with Python's standard library
- Inspired by common system administration needs
- Thanks to all contributors and users

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/lowryel/PortInspector/issues)
- **Discussions**: [GitHub Discussions](https://github.com/lowryel/PortInspector/discussions)
- **Email**: <ellowry09@gmail.com>

## 📊 Version History

### v1.0.0 (Current)

- Initial release
- Cross-platform support
- Basic and advanced features
- JSON output
- Interactive mode

### Planned v1.1.0

- Docker container detection
- Port range scanning
- GUI version
- More detailed system information

---

## 🎯 Quick Reference Card

```bash
# Most Common Commands
pi 8080                    # Find services on port
pi 8080 --kill             # Kill first service
pi 8080 --kill-all -f      # Kill all services forcefully
pi 8080 -i                 # Interactive mode
pi 8080 -d                 # Detailed info
pi 8080 -j                 # JSON output

# Aliases (once set up)
kill-port 8080             # Kill first service
show-port 8080             # Show detailed info
```

---

**Made with ❤️ for developers who've had enough of "port already in use"**
