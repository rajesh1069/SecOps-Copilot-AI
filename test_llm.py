
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()

# Initialize the AI model
model = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL"),
    max_tokens=150,
    reasoning_effort="none",
    max_retries=0
)

# Send a question to the model
response = model.invoke(
    "Explain vulnerability management in two sentences."
)

# Display the response
print("\nAI Response:")
print(response.content)

# Display token consumption
print("\nToken Usage:")
print(response.usage_metadata)
