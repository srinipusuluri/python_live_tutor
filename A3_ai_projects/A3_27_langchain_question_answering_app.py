r"""Python Zero-to-Practice | A3 AI projects | Lesson 27: 27. LangChain Question-Answering App

Create a chain that answers questions using supplied context. The prompt, the
model and the output parser are connected with the | operator.

Run:  python A3_27_langchain_question_answering_app.py

Expected output:
    Example output:
    There are 60 quiz questions.
    I don't know
"""

# pip install langchain langchain-openai
# Requires: OPENAI_API_KEY in your environment
# LangChain connects prompts, models and output tools
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# A template with blanks for the context and question
prompt = ChatPromptTemplate.from_template(
    "Answer the question using ONLY the context. If the answer is not there, say 'I don't know'.\n\n"
    "Context: {context}\n\nQuestion: {question}"
)
# temperature=0 keeps answers consistent
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
chain = prompt | llm | StrOutputParser()          # prompt -> model -> plain text

# The only facts the model is allowed to use
context = "Python Zero-to-Practice has 110 guided lessons, a 60-question quiz and an environment setup guide."
print(chain.invoke({"context": context, "question": "How many quiz questions are there?"}))
# This one is not in the context, so expect I don't know
print(chain.invoke({"context": context, "question": "Who created Java?"}))
