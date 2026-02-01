"""
Hello World example using LangChain.

Demonstrates core LangChain concepts:
- PromptTemplate: Structured prompt formatting
- FakeListLLM: A testing LLM that returns predefined responses (no API key needed)
- LLMChain-style invocation via the modern runnable interface (LCEL)
"""

from langchain_community.llms.fake import FakeListLLM
from langchain_core.prompts import PromptTemplate

def main():
    # Define a prompt template with an input variable
    prompt = PromptTemplate(
        input_variables=["topic"],
        template="Tell me a fun fact about {topic}.",
    )

    # Use FakeListLLM so this runs without an API key
    llm = FakeListLLM(
        responses=[
            "Honey never spoils! Archaeologists have found 3,000-year-old "
            "honey in Egyptian tombs that was still perfectly edible."
        ]
    )

    # Build a chain using LangChain Expression Language (LCEL)
    chain = prompt | llm

    # Run the chain
    result = chain.invoke({"topic": "bees"})

    print("=== LangChain Hello World ===")
    print(f"Prompt : Tell me a fun fact about bees.")
    print(f"Response: {result}")
    print("=============================")

    return result


if __name__ == "__main__":
    main()
