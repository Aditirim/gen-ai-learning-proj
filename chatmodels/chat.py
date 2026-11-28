from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model("groq:openai/gpt-oss-20b",temperature=1,max_tokens=200)

response=model.invoke("write a poem on AI")
print(response.content)