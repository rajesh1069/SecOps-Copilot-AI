
import streamlit as st
from chain import analyze_alert
from datetime import datetime

# 1. Configure the application
st.set_page_config(
    page_title="SecOps Copilot AI",
    page_icon="🛡️",
    layout="wide"
)

# 2. Initialize session state
if "result" not in st.session_state:
    st.session_state["result"] = None

if "request_details" not in st.session_state:
    st.session_state["request_details"] = None

# 3. Application header
st.title("🛡️ SecOps Copilot AI")

st.caption(
    "From alert fatigue to actionable intelligence."
)

st.divider()

# 4. Sidebar
with st.sidebar:

    st.header("About the Application")

    st.write(
        "An AI-powered security alert analysis "
        "assistant for infrastructure and healthcare IT."
    )

    st.divider()

    st.subheader("Technology Stack")

    st.write("🐍 Python")
    st.write("🔗 LangChain")
    st.write("🤖 OpenAI")
    st.write("📊 Streamlit")

    st.divider()

    st.subheader("Application Status")

    st.success("AI Integration Enabled")

    st.info("Version 1.0 — Learning Edition")

    st.warning(
        "Use synthetic data only. "
        "Do not enter credentials, patient data "
        "or confidential organizational information."
    )

# 5. Dashboard overview
col1, col2, col3 = st.columns(3)

col1.metric("AI Engine", "LangChain")
col2.metric("Mode", "Sandbox")
col3.metric("Execution", "Advisory")

st.divider()

# 6. Security alert input form
st.subheader("Security Alert Configuration")

with st.form("security_alert_form"):

    alert = st.text_area(
        "Security Alert Description",
        placeholder="Describe the security alert...",
        height=150,
        max_chars=1500
    )

    col1, col2 = st.columns(2)

    with col1:
        environment = st.selectbox(
            "Environment",
            [
                "Microsoft Azure",
                "Windows Server",
                "Linux Server",
                "Active Directory",
                "Windows Endpoint",
                "Healthcare IT",
                "Other"
            ]
        )

    with col2:
        severity = st.selectbox(
            "Severity",
            ["Low", "Medium", "High", "Critical"]
        )

    asset_criticality = st.selectbox(
        "Asset Criticality",
        [
            "Standard",
            "Business critical",
            "Clinical service critical"
        ]
    )

    constraints = st.text_area(
        "Remediation Constraints",
        value="No system changes without approval.",
        height=80,
        max_chars=500
    )

    synthetic_confirmed = st.checkbox(
        "I confirm that the information entered "
        "is synthetic and contains no confidential data."
    )

    submitted = st.form_submit_button(
        "🔍 Analyze Security Alert",
        type="primary",
        use_container_width=True
    )

# 7. Process the submitted request
if submitted:

    # Clear previous results
    st.session_state["result"] = None
    st.session_state["request_details"] = None

    if not alert.strip():

        st.error(
            "Please enter a security alert description."
        )

    elif not synthetic_confirmed:

        st.warning(
            "Please confirm that you are using "
            "synthetic data before proceeding."
        )

    else:

        try:

            with st.spinner(
                "Analyzing security alert... Please wait."
            ):

                result = analyze_alert(
                    alert=alert.strip(),
                    environment=environment,
                    severity=severity,
                    asset_criticality=asset_criticality,
                    constraints=constraints.strip()
                )

                # Store the AI result
                st.session_state["result"] = result

                # Store the analyzed request details
                st.session_state["request_details"] = {
                    "alert": alert.strip(),
                    "environment": environment,
                    "severity": severity,
                    "asset_criticality": asset_criticality,
                    "constraints": constraints.strip(),
                    "timestamp": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                }

            st.success(
                "Security analysis completed successfully!"
            )

        except Exception:

            st.error(
                "Unable to complete the analysis. "
                "Check your API configuration, "
                "network connection and available quota."
            )

# 8. Retrieve the stored result
result = st.session_state["result"]
details = st.session_state["request_details"]

# 9. Display the AI-generated report
if result is not None and details is not None:

    st.divider()

    st.subheader("📋 AI Security Analysis Report")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Reported Severity",
        details["severity"]
    )

    col2.metric(
        "Environment",
        details["environment"]
    )

    col3.metric(
        "Asset Criticality",
        details["asset_criticality"]
    )

    with st.expander("View analyzed request"):

        st.json(details)

    st.markdown(result["analysis"])

    st.warning(
        "AI-generated recommendations require "
        "human validation and appropriate approval."
    )

# 10. API usage dashboard
st.divider()

st.subheader("📊 API Usage & Cost Monitor")

col1, col2, col3, col4 = st.columns(4)

if result is not None:

    col1.metric(
        "Input Tokens",
        result["input_tokens"]
    )

    col2.metric(
        "Output Tokens",
        result["output_tokens"]
    )

    col3.metric(
        "Total Tokens",
        result["total_tokens"]
    )

    col4.metric(
        "Estimated Cost",
        f"${result['estimated_cost']:.6f}"
    )

    st.caption(
        f"Model: {result['model']} | "
        "Cost is estimated using configured pricing."
    )

else:

    col1.metric("Input Tokens", 0)
    col2.metric("Output Tokens", 0)
    col3.metric("Total Tokens", 0)
    col4.metric("Estimated Cost", "$0.00")

# 11. Downloadable security report
if result is not None and details is not None:

    st.divider()

    report = f"""
# SecOps Copilot AI - Security Analysis Report

Generated: {details['timestamp']}

## Alert Information

- Alert: {details['alert']}
- Environment: {details['environment']}
- Reported Severity: {details['severity']}
- Asset Criticality: {details['asset_criticality']}
- Constraints: {details['constraints']}

{result['analysis']}

## API Usage

- Model: {result['model']}
- Input Tokens: {result['input_tokens']}
- Output Tokens: {result['output_tokens']}
- Total Tokens: {result['total_tokens']}
- Estimated Cost: ${result['estimated_cost']:.8f}

---
Educational project using synthetic data.
AI recommendations require human validation.
"""

    filename = (
        "secops_report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".md"
    )

    st.download_button(
        label="📥 Download Security Report",
        data=report,
        file_name=filename,
        mime="text/markdown",
        use_container_width=True
    )

# 12. Clear the stored analysis
if st.button("🗑️ Clear Analysis"):

    st.session_state["result"] = None
    st.session_state["request_details"] = None

    st.rerun()

# 13. Application footer
st.divider()

st.caption(
    "SecOps Copilot AI v1.0 | "
    "Educational Project | "
    "Human-reviewed recommendations only"
)
