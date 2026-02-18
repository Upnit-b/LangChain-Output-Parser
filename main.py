from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

def main():
    load_dotenv()
    model = ChatGroq(model="meta-llama/llama-4-maverick-17b-128e-instruct")

    template1 = PromptTemplate(template="Write a detailed report on {topic}", input_variables=['topic'])

    template2 = PromptTemplate(template="Write a 5 line summary for the {text}", input_variables=['text'])

    parser = StrOutputParser()

    chain = template1 | model | parser | template2 | model | parser

    response = chain.invoke({'topic': 'India'})
    print(response)

if __name__ == "__main__":
    main()
