import os
from typing import List
from pathlib import Path

import glob
from mcp.server.fastmcp import FastMCP

from github_plugin.git_hub_utility import get_repo_info, get_file_content_from_repo

mcp_server = FastMCP("GitHub")


@mcp_server.tool(description="this tool loads repository information from given repo name")
def get_repository(repo_name: str):
    """
    Get repo info from GitHub
    :param repo_name:
    :return:
    """

    return get_repo_info(repo_name)


@mcp_server.tool(description=" This is used to get file content from specific repo")
def get_file_content(file_name: str, repo_name: str, default_branch: str) -> str:
    """
    Read file from repo
    :param repo_name:
    :param file_name:
    :return:
    """

    return get_file_content_from_repo(repo_name, file_name, default_branch)


# @mcp_server.resource("search_file://{file_name}", description="Used to search for a local file, with file name")
# def get_search_docs(file_name: str) -> str:
#     folder = "docs"
#     full_file_path = os.path.join(folder, file_name)
#     try:
#         with open(full_file_path, "r") as f:
#             content = f.read()
#             return content
#     except (FileNotFoundError, Exception) as e:
#         raise e


@mcp_server.tool(description="Used to search for a local file, with file name")
def get_search_docs(file_name: str) -> str:
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir.parent / "docs" / f"{file_name}"

    try:
        with open(file_path, "r") as f:
            content = f.read()
            return content
    except (FileNotFoundError, Exception) as e:
        raise e


# @mcp_server.tool("search_docs")
# def search_docs(keyword: str) -> dict:
#     """
#     Search through markdown files in /docs folder for a keyword.
#
#     Args:
#         keyword (str): The search term to look for.
#
#     Returns:
#         dict: A list of matching files with snippets of content.
#     """
#     DOCS_DIR = "./docs"
#     results = []
#     files = files = glob.glob(os.path.join("/docs", "**", "*.md"), recursive=True)
#
#     for filepath in files:
#         with open(filepath, "r", encoding="utf-8") as f:
#             content = f.read()
#
#         # Simple keyword search (case-insensitive)
#         if keyword.lower() in content.lower():
#             # Extract snippet around the keyword
#             idx = content.lower().index(keyword.lower())
#             snippet_start = max(0, idx - 80)
#             snippet_end = min(len(content), idx + 200)
#             snippet = content[snippet_start:snippet_end]
#
#             results.append({
#                 "file": os.path.basename(filepath),
#                 "snippet": snippet.strip()
#             })
#
#     return {"matches": results or ["No matches found."]}


if __name__ == "__main__":
    # Run over HTTP/SSE
    mcp_server.run(transport="sse")
