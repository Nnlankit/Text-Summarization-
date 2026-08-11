from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field
from typing import List
from langchain_core.output_parsers import PydanticOutputParser

class Summary(BaseModel):
    summary: str = Field(description="A concise summary of the text")
    key_points: List[str] = Field(description="Important points from the text")
    conclusion: str = Field(description="The main conclusion of the text")

llm = ChatOllama(
    model="llama3.2",
    temperature=0.9
)

structured_llm = llm.with_structured_output(Summary)

# parser = PydanticOutputParser(pydantic_object=Summary)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert text summarization assistant.

Summarize the provided text clearly and concisely.

Return:
1. Short Summary 
2. Key Points should be less than 10
3. Important Conclusion

Do not add information that is not present in the text.
"""
    ),
    (
        "human", "{input}"
        
    )
])



chain = prompt | structured_llm

result = chain.invoke("")

print(result)



