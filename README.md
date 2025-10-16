##  `README.md`

```markdown
# AVA MCP Server – Gmail Draft Tool

This project implements a minimal [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol/mcp) server named **AVA**, exposing a single tool: `write_email_draft`.

The tool is specifically designed to create **Gmail drafts**, allowing AI agents like Claude to generate structured email content and save it directly to your Gmail account — without sending anything. This enables safe, reviewable automation of email workflows, such as follow-ups, summaries, or outreach messages.

It integrates with the Gmail API using OAuth2 authentication, ensuring secure access and user control. The server receives structured tool calls and responds with metadata including the draft ID, making it ideal for real-world AI integrations.

---

##  AVA MCP – Gmail Draft Architecture Pipeline

```plaintext
┌────────────────────────────┐
│        Claude AI           │
│        (MCP client)        │
└────────────┬───────────────┘
             │  Tool Call: write_email_draft
             ▼
┌────────────────────────────┐
│      MCP Server (AVA)      │
│  mcp-server-draft.py       │
│  └── gmail.py              │
│  └── .env config           │
└────────────┬───────────────┘
             │  Uses credentials from .env
             ▼
┌────────────────────────────┐
│  Gmail API (OAuth2 Auth)   │
│  via Google Cloud Console  │
│  Project: ava-mcp-475222   │
└────────────┬───────────────┘
             │  Creates draft
             ▼
┌────────────────────────────┐
│     Gmail Draft Created    │
│  (Returns draft ID + meta) │
└────────────────────────────┘
```

---

##  Component Highlights

- **Claude AI**: Sends structured tool calls via MCP (e.g., `write_email_draft`)
- **MCP Server (AVA)**: Receives tool calls, loads Gmail credentials from `.env`, and handles logic via `gmail.py`
- **Google Cloud Console**: Hosts the OAuth2 credentials (`credentials.json`) and authorizes access to the Gmail API
- **Gmail API**: Receives the request and creates a draft in your Gmail account

---

Let me know if você quiser essa arquitetura em formato de imagem para usar em slides, Loom ou GitHub — posso gerar isso para você também!


##  Features

-  MCP-compliant server using `FastMCP`
-  Gmail API integration via OAuth2
-  Secure credential handling via `.env`
-  Compatible with Claude and MCP Inspector

---

##  Project Structure

```
mcp-email-draft/
├── .env                    # Environment variables for Gmail credentials and sender email
├── mcp-server-draft.py     # Main MCP server file exposing the write_email_draft tool
├── gmail.py               # Gmail API logic: authentication and draft creation
├── pyproject.toml         # Python project metadata and dependencies
├── credentials.json       # OAuth2 client credentials from Google Cloud Console
├── token.json             # Gmail API token generated after authentication
├── README.md              # Project documentation (this file)
```

---

##  Setup Instructions

### 1. Clone or create the project folder

```bash
cd C:/Users/carll/Desktop
mkdir mcp-email-draft
cd mcp-email-draft
```

### 2. Install [uv](https://docs.astral.sh/uv/getting-started/installation/)

```bash
curl -Ls https://astral.sh/uv/install.sh | sh
```

Or follow platform-specific instructions from the [official docs](https://docs.astral.sh/uv/getting-started/installation/).

### 3. Install Python dependencies

```bash
uv pip install google-api-python-client google-auth-oauthlib python-dotenv mcp[cli]
```

Or use `pyproject.toml`:

```toml
[project]
name = "ava-email-draft"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "google-api-python-client>=2.167.0",
    "google-auth-oauthlib>=1.2.2",
    "python-dotenv>=1.0.0",
    "mcp[cli]>=1.6.0"
]
```

---

##  Gmail API Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/auth/audience?project=ava-mcp-475222)
2. Create OAuth credentials for a desktop app
3. Download `credentials.json` and place it at:

```
C:\Users\carll\Desktop\mcp-email-draft
```

4. Run the server once to trigger OAuth flow and generate `token.json`

---

##  .env File

Create a `.env` file in the project root:

```env
USER_EMAIL=carlloswattsnogueira@gmail.com
GOOGLE_CREDENTIALS_PATH=C:/Users/carll/Desktop/mcp-email-draft/credentials.json
GOOGLE_TOKEN_PATH=C:/Users/carll/Desktop/mcp-email-draft/token.json
```

---

##  Claude Integration

1. Go to [Claude Connectors](https://claude.ai/settings/connectors)
2. Paste the following MCP server configuration:

```json
{
  "mcpServers": {
    "AVA": {
      "command": "C:/Users/carll/.local/bin/uv.exe",
      "args": [
        "--directory",
        "C:/Users/carll/Desktop/mcp-email-draft",
        "run",
        "mcp-server-draft.py"
      ]
    }
  }
}
```

---

##  Usage Example

Once Claude is connected, use this prompt:

> Use the `write_email_draft` tool with the following parameters:  
> - `recipient_email`: `"carllos@example.com"`  
> - `subject`: `"Follow-up on our meeting"`  
> - `body`: `"Hi Carllos, thank you again for your time today. Looking forward to the next steps!"`

Claude will return the Gmail draft ID and metadata.

---

##  Credentials

This project uses Gmail OAuth2 credentials stored locally in:
credentials.json 
token.json 
.env


These files are **excluded from version control** and must be created manually by each user. 
---

##  License

This project is for demonstration and evaluation purposes only.  
No affiliation with Google or Anthropic.

```

