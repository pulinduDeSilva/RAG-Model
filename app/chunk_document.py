from langchain_text_splitters import RecursiveCharacterTextSplitter
import doc_loader as doc

def split_documents(documents):
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=120
    )

    chunks = splitter.split_documents(documents)
    
    for chunk in chunks:
        print("---------------\n\n" ,chunk.page_content )

    return chunks

document = doc.load_doc("data/knowledge_base.txt")

#to check the chunk length of doc
"""for doc in document:
    print(len(doc.page_content))
"""

split_documents(document)