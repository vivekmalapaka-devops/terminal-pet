"""Git hooks setup for Terminal Pet."""

import os
import subprocess
from pathlib import Path

from .constants import Colors


def setup_hooks():
    """Set up global git hooks to feed pet on commits."""
    hooks_dir = Path.home() / ".git-hooks"
    hooks_dir.mkdir(parents=True, exist_ok=True)

    # Get the path to the CLI module
    cli_path = Path(__file__).parent / "cli.py"

    # Create post-commit hook
    post_commit = hooks_dir / "post-commit"
    hook_content = f"""#!/bin/bash
python3 "{cli_path}" commit 2>/dev/null
"""

    with open(post_commit, "w") as f:
        f.write(hook_content)

    # Make executable
    os.chmod(post_commit, 0o755)

    # Configure git to use global hooks
    subprocess.run(
        ["git", "config", "--global", "core.hooksPath", str(hooks_dir)],
        capture_output=True
    )

    print()
    print(f"    {Colors.BRIGHT_GREEN}🔧 Git hooks installed!{Colors.RESET}")
    print()
    print(f"    {Colors.DIM}Hook location:{Colors.RESET} {hooks_dir}")
    print(f"    {Colors.BRIGHT_CYAN}Now every git commit will feed your pet 🍖{Colors.RESET}")
    print()
    print(f"    {Colors.DIM}To remove: git config --global --unset core.hooksPath{Colors.RESET}")
    print()
