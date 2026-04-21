# brave-search — Hermes Agent Plugin

Adds a `brave-search` tool to Hermes that lets the agent search the web via the [Brave Search API](https://brave.com/search/api/).


---

## Installation

**1. Copy the plugin into Hermes's plugin directory and enable:**

```bash
cp -r brave-search ~/.hermes/plugins/

hermes plugins enable brave-search

```

**2. Set your API key:**

```bash
hermes config set BRAVE_API_KEY your_key_here
```

To make it permanent, add that line to your ``~/.hermes/.env``

Restart Hermes 
```bash 
hermes gateway restart

```

**3. Start Hermes:**

```bash
hermes 
```

You should see `brave_search: brave_search` in the tool list at startup. Confirm with `/plugins` — it should show:

```
Plugins (1):
  ✓ brave_search v1.0.0 (1 tools, 0 hooks)
```

---
## Notes 

Plugins are disabled by default for security — you must explicitly enable them.

---
## Usage

Just ask naturally. The agent will call the tool when it needs current information:

```
What's in the news today?
Who won last night's game?
What's the latest version of Python?
```

