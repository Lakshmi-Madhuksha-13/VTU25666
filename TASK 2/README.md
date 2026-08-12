# Creative Story MCP Server

A beginner-friendly Python Model Context Protocol (MCP) server that generates complete, creative stories based on user-supplied topics and automatically saves them as `.txt` files in a `stories/` directory.

No external API keys, local models, or internet connection are required.

## Project Architecture

```text
              MCP Inspector
                    │
                    │ STDIO
                    ↓
              ┌─────────────┐
              │  server.py  │
              │             │
              │ MCP Server  │
              └──────┬──────┘
                     │
                     └─► Dynamic Story Engine (Offline, 0 API Keys)
                            │
                            ▼
                         stories/
                            │
                            └─► [filename].txt
```

---

## Requirements

* Python 3.10 or newer
* Node.js / `npx` (for starting the MCP Inspector)

---

## Step-by-Step Installation

### 1. Create a virtual environment

Open your command prompt and navigate to the project directory:

```cmd
python -m venv .venv
```

Activate the virtual environment:

```cmd
.venv\Scripts\activate
```

### 2. Install dependencies

```cmd
pip install -r requirements.txt
```

---

## How to Start and Configure MCP Inspector

### 1. Launch MCP Inspector

Run the following command in your terminal:

```cmd
npx @modelcontextprotocol/inspector
```

It will ask you to install the package if you haven't already. Confirm with `y`. The terminal will output a local address (usually `http://localhost:6274`). Open this link in your web browser.

### 2. Configure the connection

In the MCP Inspector UI web page:
* Select **STDIO** as the transport type.
* **Command:** Enter the absolute path to your virtual environment's Python executable.
  * *Example:* `C:\Users\LENOVO\OneDrive\Desktop\VELTECH\IHL - 2\TASK 2.2\.venv\Scripts\python.exe`
* **Arguments:** Enter the absolute path to `server.py`.
  * *Example:* `C:\Users\LENOVO\OneDrive\Desktop\VELTECH\IHL - 2\TASK 2.2\server.py`

Click **Connect**.

---

## Usage

Go to the **Tools** tab in the Inspector interface and select `write_creative_story`.

### Arguments:
* `prompt` (Required): The story topic/prompt (e.g. `A lonely lighthouse keeper discovers that the lighthouse is protecting an ancient creature beneath the sea.`)
* `filename` (Optional): Custom name for the output file (e.g. `lighthouse.txt`)

Click **Run Tool**.
The server will construct a story based on your topic and save it under the `stories/` folder.
