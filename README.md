# mcp-server-adtech-attribution

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A **Model Context Protocol (MCP)** server for **Advertising Technology (AdTech)** teams to inspect Server-to-Server (S2S) conversion events, verify postback signatures, and diagnose campaign attribution discrepancies directly from AI assistants.

## ✨ Features
- **Postback Verification:** Validate S2S conversion payloads, click IDs (`gclid`, `fbclid`, `ttclid`), and HMAC signatures.
- **Attribution Diagnostics:** Compare click-to-conversion windows and detect dropped or duplicate conversion events.
- **Channel Health Summary:** Aggregate conversion rates and latency metrics across ad networks.
- **Read-Only Guardrails:** Safe inspection tools with strict input validation and PII redaction.

## 🚀 Quick Start

```bash
pip install -e .
python server.py
```

## ⚙️ MCP Client Configuration

```json
{
  "mcpServers": {
    "adtech-attribution": {
      "command": "python",
      "args": ["/path/to/mcp-server-adtech-attribution/server.py"]
    }
  }
}
```

## 🛠️ Available Tools
| Tool | Description |
| :--- | :--- |
| `verify_s2s_postback` | Validates a Server-to-Server postback URL and required tracking parameters. |
| `analyze_attribution_window` | Checks whether a conversion timestamp falls within the configured attribution window. |
| `detect_duplicate_conversions` | Identifies duplicate transaction IDs or click IDs in a conversion batch. |

## 📄 License
MIT © [Biswajit Kundu](https://biswajitkundu.com)
