from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
llm = HuggingFaceEndpoint(
    repo_id="thinkingmachines/Inkling-2-Mini",
    # I can't find any free model with inference provider
    temperature=0.7,
    max_tokens=1024,
)
model = ChatHuggingFace(llm=llm)
response = model.invoke("write a poem on AI")
print(response.content)