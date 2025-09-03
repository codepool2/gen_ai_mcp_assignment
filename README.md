# MCP Server – GitHub Repository Tools

This project exposes an **MCP (Model Context Protocol) server** with three tools to interact with GitHub repositories and local files. The server is designed to be run using `apprunner.py`.

---

## 🚀 Features

The MCP server provides the following tools:

1. **`get_repository(repo_name: str)`**  
   Loads repository information for the given GitHub repository name.

2. **`get_file_content(file_name: str, repo_name: str, default_branch: str) -> str`**  
   Retrieves the content of a specific file from the specified repository and branch.

3. **`search_file(file_name: str)`**  
   Searches for a local file by its name.

---

## ⚙️ Environment Variables

Before running, set the following environment variables in your shell or `.env` file:

```bash
GITHUB_REPO_NAME=<your_repo_name>
AZURE_OPENAI_API_KEY=<your_api_key>
AZURE_OPENAI_ENDPOINT=<your_url>
```

---

## ▶️ Running the Server

To start the MCP server, run:

```bash
python apprunner.py
```

This will spin up the server and expose the three tools.

---

## 💡 Example Query

The following query will be executed via the MCP agent:

```text
Get repo of name {GITHUB_REPO_NAME} from GitHub
```

---

## 📄 Sample Demo Response

See [Demo Logs](demo_logs.txt) for an example run and output.

---

## 📚 Notes

- Ensure that `apprunner.py` has access to the environment variables.
- Requires Python 3.9+
- MCP clients (like Claude Desktop or LangChain MCP adapter) can consume the tools directly.

---
