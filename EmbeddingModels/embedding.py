from dotenv import load_dotenv
load_dotenv()
from langchain_openai import OpenAIEmbeddings

embeddings = OpenAIEmbeddings(
    model = 'text-embedding-3-large',
    dimensions = 64,
)
text = ["My name is Mudit Chauhan",
        "I live in Faridbad, Haryana",
        "I am from Uttarakhand"
]

vector = embeddings.embed_documents(text)

#vector = embeddings.embed_query("My name is Mudit Chauhan")

print(vector)