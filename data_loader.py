from langchain_community.document_loaders import TextLoader, UnstructuredExcelLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_documents():
    template_loader = UnstructuredExcelLoader("Own funds template.xlsx", mode="elements")
    rulebook = TextLoader("Own Funds.txt", encoding='utf-8')
    instructions_loader = TextLoader("Own Funds Instructions.txt", encoding='utf-8')
    
    docs = rulebook.load() + instructions_loader.load() + template_loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=60)
    chunks = text_splitter.split_documents(docs)
    
    return chunks
