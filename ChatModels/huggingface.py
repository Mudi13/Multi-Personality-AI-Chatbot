# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# llm = HuggingFaceEndpoint(
#     repo_id="deepseek-ai/DeepSeek-R1",
#     )

# model = ChatHuggingFace(llm=llm)

# response = model.invoke("Mca vs Btech")


from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model("gpt-6-luna")

response = model.invoke("Explain MCA vs BTech")

print(response.content)

