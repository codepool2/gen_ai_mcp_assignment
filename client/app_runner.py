import asyncio
import os

from dotenv import load_dotenv

from client.mcp_client import query
load_dotenv()


async def main():
    repo_name = os.getenv("GITHUB_REPO_NAME",default="codepool2/gen_ai_bootcamp")
    result = await query(f"Get repo of name {repo_name}  from GitHub")

    print(f"Loaded Repository Details: \n {result}")
    get_file_content_query = f"You will be given repo details: {result}, In given repo FullName, from Default_branch, get content from file 'README.md'"
    file_content = await query(get_file_content_query)
    # print("File Content")
    print(file_content)
    print(f"\n Loaded file content: \n {file_content}")
    doc_search = await  query("search doc with name 'api_guide.md' ")
    print(f"\n Loaded doc : \n {doc_search}")


asyncio.run(main())
