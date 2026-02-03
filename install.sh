#!/bin/bash
# Install terminal-pet as a global command

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Create symlink in /usr/local/bin
echo "Installing terminal-pet..."

# Make pet.py executable
chmod +x "$SCRIPT_DIR/pet.py"

# Create wrapper script
cat > /usr/local/bin/pet << EOF
#!/bin/bash
python3 "$SCRIPT_DIR/pet.py" "\$@"
EOF

chmod +x /usr/local/bin/pet

echo "Done! Try running: pet new"
echo ""
echo "Optional: Add git hook to feed your pet on commits:"
echo "  pet setup-hooks"
