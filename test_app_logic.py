
from chain import analyze_alert

# Call our reusable analysis function
result = analyze_alert(
    alert="Critical security patch missing on DEMO-VM-01",
    environment="Microsoft Azure",
    severity="Critical",
    asset_criticality="Business critical",
    constraints="Approved maintenance window only"
)

# Display the security analysis
print("\nSECOPS COPILOT AI")
print("=" * 50)

print("\nSecurity Analysis:")
print(result["analysis"])

# Display API usage
print("\nAPI Usage")
print("=" * 50)

print("Model:", result["model"])
print("Input Tokens:", result["input_tokens"])
print("Output Tokens:", result["output_tokens"])
print("Total Tokens:", result["total_tokens"])

print(
    f"Estimated Cost: ${result['estimated_cost']:.8f}"
)

print("\nAnalysis Data Type:")
print(type(result["analysis"]))
