from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
import os

load_dotenv()
client = AzureChatOpenAI(model=os.environ["AZURE_LLM_MODEL"],
                         api_key=os.environ["AZURE_OPENAI_API_KEY"],
                         api_version='2024-02-01',
                         azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"]
                         )
print("client initialized succesfully")
