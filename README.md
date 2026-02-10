# 🌐 MCP Server: Web Reader for OpenCode

This project is a local MCP (Model Context Protocol) server written in Python. It allows your OpenCode agent (or any MCP-compatible client) to browse the Internet, read HTML content from web pages, and extract useful text for analysis.

## 📋 Prerequisites

- Python 3.10+ installed on your machine.
- OpenCode (or another MCP client).

## 🚀 Installation

If you're getting this code for the first time, you need to rebuild the virtual environment.

1. Open a terminal at the root of the project.

2. Create the virtual environment (an isolated box for dependencies):

```bash
python -m venv .venv
```

3. Activate the environment:

**Windows (PowerShell):**

```powershell
.venv\Scripts\activate
```

**Mac / Linux:**

```bash
source .venv/bin/activate
```

4. Install the dependencies:

```bash
pip install fastmcp requests beautifulsoup4
```

## ⚙️ Configuration in OpenCode

For the agent to use this server, you need to add it to your configuration file (`opencode.json` or `opencode.jsonc`).

⚠️ **Important**: You must use absolute paths to your project folder.

Add this block in the "mcp" section:

```json
{
  "mcp": {
    "web-reader": {
      "type": "local",
      "command": [
        "C:\\Path\\To\\Your\\Project\\.venv\\Scripts\\python.exe",
        "C:\\Path\\To\\Your\\Project\\server.py"
      ],
      "enabled": true
    }
  }
}
```

## 🎮 Usage

Once configured (restart OpenCode if necessary), the agent will have access to the `lire_page_web` tool.

**Example prompts:**

- "Go to the URL https://example.com and summarize the content for me."
- "Analyze the documentation at this address http://localhost:8000/docs.html and find the installation section."

## 🛠 Troubleshooting

If the server appears as "Disabled" or "Failed":

1. Verify that the paths in `opencode.json` are correct and absolute.

2. Make sure you have installed the dependencies in the `.venv`.

3. Test the server manually in a terminal to see errors:

```bash
# Windows
& ".\.venv\Scripts\python.exe" server.py

# Mac/Linux
./.venv/bin/python server.py
```
