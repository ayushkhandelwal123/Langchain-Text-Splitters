from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('../Langchain Document Loaders/Langchain Notes.pdf')

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=25,
    separator=''
)

result = splitter.split_documents(docs)

for doc in result:
    # print(doc.metadata)
    print(doc.page_content)
    print('---')
