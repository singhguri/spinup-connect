# Spinup Connect

Use one open model, running on a GPU rented for you, in **Hermes Agent**, **OpenCode**, **Claude Code** or your own code.

[Spinup](https://spinnup.ca) rents the GPU, loads the model and deletes the server when you stop. This repository holds the open source part: the Hermes plugin, and how each tool connects.

| Tool | How it connects | Guide |
| --- | --- | --- |
| Hermes Agent | A plugin with sign-in in the browser | [hermes/](hermes/) |
| OpenCode | One line: `opencode auth login` | [opencode.md](opencode.md) |
| Claude Code | One line, adds a second command `claude-spinup` | [claude-code.md](claude-code.md) |
| Your own code | The OpenAI chat API at `https://spinnup.ca/v1` | below |

```python
from openai import OpenAI

ai = OpenAI(base_url="https://spinnup.ca/v1", api_key="your key")
r = ai.chat.completions.create(model="spinup", messages=[{"role": "user", "content": "Hello"}])
print(r.choices[0].message.content)
```

The model name is always `spinup`. It means "whatever I am running now".

## Does it work?

On December 28, 2026 each tool got the same broken program ([test-job/](test-job/), five of six tests failing) and could only read and edit files. One run each:

| Model | Hermes | OpenCode | Claude Code |
| --- | --- | --- | --- |
| Qwen4 35B | 61 s, 6 of 6 | 105 s, 6 of 6 | 27 s, 6 of 6 |
| gpt-oss 20B | 50 s, 6 of 6 | 38 s, 6 of 6 | 44 s, 6 of 6 |

All three tools on gpt-oss 20B cost 28 cents together, start and download included. [The full story, with what broke](https://spinnup.ca/guides/one-gpu-three-agents).

## Before you start

- Spinup is a paid service and invite-only for now. Sign in at [spinnup.ca](https://spinnup.ca) to join the list.
- You pay for the time the server runs. There is no charge per token.
- The Spinup app and server are not open source. What is in this repository is, under the MIT licence.

I make Spinup. If something here does not work, [open an issue](https://github.com/singhguri/spinup-connect/issues).
