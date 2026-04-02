from langchain_community.document_loaders import TextLoader

def load_doc(file_path):
    Load = TextLoader(file_path)
    document = Load.load()
    return document

