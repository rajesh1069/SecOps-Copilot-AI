
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.callbacks import get_usage_metadata_callback

# Step 1: Load environment variables
load_dotenv()

# Step 2: Create the prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a security operations analyst. "
        "Provide concise and safe recommendations. "
        "Do not invent evidence. "
        "Require approval before making changes."
    ),
    (
        "human",
        """
        Analyze this security alert:

        Alert: {alert}
        Environment: {environment}
        Severity: {severity}

        Provide:
        1. Alert summary
        2. Potential risk
        3. Three investigation steps

        Keep the answer under 100 words.
        """
    )
])

# Step 3: Initialize the AI model
model = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL"),
    max_tokens=250,
    reasoning_effort="none",
    max_retries=0
)

# Step 4: Initialize the output parser
parser = StrOutputParser()

# Step 5: Build the LangChain pipeline
chain = prompt | model | parser

# Step 6: Define synthetic input
inputs = {
    "alert": "Critical security patch missing",
    "environment": "Microsoft Azure",
    "severity": "Critical"
}

# Step 7: Execute the chain and capture token usage
with get_usage_metadata_callback() as callback:
    result = chain.invoke(inputs)

# Step 8: Display the AI-generated report
print("\nSECOPS COPILOT AI")
print("=" * 50)

print("\nSecurity Analysis:")
print(result)

print("\nResult Data Type:")
print(type(result))

print("\nToken Usage:")
print(callback.usage_metadata)
