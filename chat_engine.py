import os
from langchain_openai import ChatOpenAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

conversation_memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True,
    output_key="answer"
)

CUSTOM_PROMPT = """
You are a helpful AI assistant that answers questions based on the provided PDF documents.
Use the following pieces of context to answer the question at the end.
If you don't know the answer from the documents, say "I couldn't find this information in the uploaded documents."
Always be clear, concise, and accurate.

Context:
{context}

Question: {question}

Helpful Answer:
"""

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=CUSTOM_PROMPT
)


def get_answer(question: str, vector_store) -> dict:
    """Get an answer to a question using the vector store."""
    try:
        llm = ChatOpenAI(
            model="gpt-4o",
            temperature=0.2,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )

        retriever = vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 4}
        )

        chain = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=retriever,
            memory=conversation_memory,
            return_source_documents=True,
            combine_docs_chain_kwargs={"prompt": prompt}
        )

        result = chain.invoke({"question": question})
        answer = result.get("answer", "Sorry, I could not find an answer.")

        sources = []
        for doc in result.get("source_documents", []):
            snippet = doc.page_content[:200].strip().replace("\n", " ")
            sources.append(f"...{snippet}...")

        return {
            "answer": answer,
            "sources": sources[:3]
        }

    except Exception as e:
        return {
            "answer": f"Error generating answer: {str(e)}",
            "sources": []
        }


def reset_memory():
    """Reset conversation memory."""
    conversation_memory.clear()
