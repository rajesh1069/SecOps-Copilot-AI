
from langchain_core.prompts import ChatPromptTemplate

# Step 1: Create a reusable prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a security operations analyst. "
        "Provide concise, safe recommendations. "
        "Do not invent evidence."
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
        """
    )
])

# Step 2: Define dynamic input values
inputs = {
    "alert": "Unauthorized access attempt to a demo EHR system",
    "environment": "Healthcare IT",
    "severity": "High"
}

# Step 3: Populate the prompt template
formatted_prompt = prompt.invoke(inputs)

# Step 4: Display the formatted messages
print(formatted_prompt.to_string())
