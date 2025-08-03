import re

def analyze_contract(code: str) -> str:
    issues = []
    if "tx.origin" in code:
        issues.append("Use of tx.origin detected. Consider using msg.sender.")
    if "call.value" in code:
        issues.append("Use of call.value detected. Consider using call with value and checks-effects-interactions pattern.")
    if not "require" in code:
        issues.append("No require statements found. Ensure input validation.")
    return "\n".join(issues) if issues else "No major issues detected."
