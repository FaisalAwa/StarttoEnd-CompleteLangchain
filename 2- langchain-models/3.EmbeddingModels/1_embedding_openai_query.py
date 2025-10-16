from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

# Set API key directly (hardcoded)
os.environ["OPENAI_API_KEY"] = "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"

embedding = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)

result = embedding.embed_query("Delhi is the capital of India")

print(str(result))