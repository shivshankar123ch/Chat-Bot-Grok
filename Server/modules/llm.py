import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
# from langchain.chains import RetrievalQA
from langchain.chains import RetrievalQA




load_dotenv()
GROQ_API_KEY = os.environ.get("GROQ_API_KEYS")

def get_llm_chain(vetorstore):
    llm = ChatGroq(
        groq_api_key = GROQ_API_KEY,
        model_name ="llama3-700-8192"
    )
    retriever = vectorstore.as_retriver(search_kwargs={"k":3})
    return RetrivalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents = True
    )

