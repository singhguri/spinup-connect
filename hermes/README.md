# Spinup for Hermes

Run Hermes on an open model that has its own rented server. [Spinup](https://spinnup.ca) starts Qwen, Gemma, gpt-oss or a GGUF model from Hugging Face on a rented GPU. This plugin adds that running model to Hermes.

![Spinup asks before Hermes gets a key](https://raw.githubusercontent.com/singhguri/spinup-connect/main/docs/allow.png)

## Set it up

1. In Spinup, pick a model and press Start. Most are ready in 3 to 10 minutes.
2. Install the plugin: `hermes plugins install https://spinnup.ca/hermes/spinup.git`, or by name from the Hermes catalog if you see it there.
3. In Hermes Desktop, open Settings, Providers, Accounts and choose Spinup. Your browser opens. Press Allow.

Without the desktop app, make a key in Spinup under Account, save it as `SPINUP_API_KEY`, then pick Spinup in `hermes model`.

The model is always called `spinup`. When you stop one model and start another, Hermes uses the new one and you change nothing.

## Good to know

- Spinup is a paid service and **invite-only for now**. Signing in at spinnup.ca puts you on the list.
- You pay for the time the server runs, not for tokens. The price of the first hour is shown before you start.
- After 30 minutes without a message the server is deleted and the cost stops. You can set that from 10 minutes to 12 hours. If you want Hermes to work on a schedule, a model has to be running at that moment.
- An open model of this size makes more mistakes than the largest commercial ones. Check its work.

## What it sends, and where

- It talks only to `https://spinnup.ca`.
- When you sign in, it sends the name of your computer, so that you can tell your devices apart in Spinup.
- Your messages, tool descriptions and tool results go through spinnup.ca to the server you rented. Spinup does not store or log them. The company that owns the GPU is Hostinger, Runpod, Vast.ai or GPU.ai, and the app shows which one.
- Hermes stores the key as `SPINUP_API_KEY`. You can take it back in Spinup, under Hermes.
- It has no tools, hooks, background processes, usage tracking or self-updates.

I make both Spinup and this plugin. Questions: hello@spinnup.ca
