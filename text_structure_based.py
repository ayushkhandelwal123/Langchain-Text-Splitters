from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
LangChain is a framework for developing applications powered by language models. It can be used for chatbots, Generative Question-Answering (GQA), summarization, and much more.

LangChain provides a standard interface for all LLMs, as well as a toolkit of components to build applications. It includes prompt management, memory, agents, and document loaders.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=10
)

chunks = splitter.split_text(text)

print(len(chunks))
print(chunks)