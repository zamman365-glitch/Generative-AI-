from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

model=init_chat_model("google_genai:gemini-3.5-flash-lite",temperature=1.0,max_output_tokens=20)
# temperature:- increase creativity, max_output_tokens:- limits the length of the output

response=model.invoke("write a poem about the beauty of women")

print(response.content)