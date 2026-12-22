
from langchain_core.messages import AIMessage
from langchain_core.output_parsers import StrOutputParser

# Step 1: Create a simulated AI response
response = AIMessage(
    content="Investigate failed login attempts "
            "and review authentication logs.",
    usage_metadata={
        "input_tokens": 13,
        "output_tokens": 55,
        "total_tokens": 68
    }
)

# Step 2: Display the original response
print("Original AI Response:")
print(response)

print("\nOriginal Data Type:")
print(type(response))

# Step 3: Initialize the output parser
parser = StrOutputParser()

# Step 4: Extract the text
result = parser.invoke(response)

# Step 5: Display the parsed response
print("\nParsed Response:")
print(result)

print("\nParsed Data Type:")
print(type(result))

# Step 6: Display metadata from original response
print("\nToken Usage:")
print(response.usage_metadata)
