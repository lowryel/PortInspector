#!/bin/bash
# Install port-inspector

echo "🔧 Installing Port Inspector..."

# Create directory
mkdir -p ~/.local/bin

# Copy script
cp port_inspector.py ~/.local/bin/port-inspector
chmod +x ~/.local/bin/port-inspector

# Add alias to shell config
SHELL_CONFIG="$HOME/.bashrc"
if [ -f "$HOME/.zshrc" ]; then
    SHELL_CONFIG="$HOME/.zshrc"
fi

echo "alias pi='~/.local/bin/port-inspector'" >> $SHELL_CONFIG

echo "✅ Installation complete!"
echo "💡 Usage: pi 8080"
echo "💡 For more options: pi --help"
