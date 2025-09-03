import asyncio

from client.mcp_client import query


async def main():
    result = await query("Get repo of name codepool2/gen_ai_bootcamp  from GitHub")

    print(f"Loaded Repository Details: \n {result}")
    get_file_content_query = f"You will be given repo details: {result}, In given repo FullName, from Default_branch, get content from file 'Pipfile'"
    file_content = await query(get_file_content_query)
    # print("File Content")
    print(file_content)
    print(f"\n Loaded file content: \n {file_content}")
    doc_search = await  query("search doc with name 'api_guide.md' ")
    print(f"\n Loaded doc : \n {doc_search}")


asyncio.run(main())
