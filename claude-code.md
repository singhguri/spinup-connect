# Claude Code on your own model

This adds a second command, `claude-spinup`. Your normal `claude` keeps its own account and settings.

1. In [Spinup](https://spinnup.ca), pick a model and press Start.
2. Open the Hermes tab, find Claude Code and copy the line. It has a one-time code that works for 15 minutes.

   ```sh
   # Mac and Linux
   curl -fsSL https://spinnup.ca/t/your-code/claude.sh | sh
   ```

   ```powershell
   # Windows
   irm https://spinnup.ca/t/your-code/claude.ps1 | iex
   ```

3. Type `claude-spinup`.

You can open the address in a browser first and read the script. It saves a key in `~/.spinup/claude-key` and writes one small command file next to `claude`.

Anthropic does not support other models in Claude Code. Reading, writing and running commands work. Some features may not.

To remove it, delete the `claude-spinup` file and the `~/.spinup` folder, and delete the key in Spinup under Account.
