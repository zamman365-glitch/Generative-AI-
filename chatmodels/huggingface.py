
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
import os
llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
    max_new_tokens=100,
    temperature=0.7
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("How are you?")

print(response.content)