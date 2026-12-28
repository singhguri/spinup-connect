# OpenCode on your own model

1. In [Spinup](https://spinnup.ca), pick a model and press Start.
2. Open the Hermes tab, find OpenCode and copy the line. It has a one-time code that works for 15 minutes:

   ```sh
   opencode auth login https://spinnup.ca/t/your-code
   ```

3. Start `opencode`, type `/models` and pick the one under Spinup.

OpenCode asks Spinup at every start which model is running and how much it can read at once, so there is no config file to edit. If the model can look at pictures, OpenCode knows that too.

## By hand

Any OpenAI-style provider entry works. Make a key in Spinup under Account and use:

- Address: `https://spinnup.ca/v1`
- Model: `spinup`

## What the line does

The one-time code is swapped for a key that belongs to OpenCode alone. OpenCode saves it with its other sign-ins. Delete the key in Spinup, under Account, and OpenCode is disconnected.
