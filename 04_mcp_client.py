import importlib.util


# ==========================================
# LOAD OUR MCP SERVER
# ==========================================

spec = importlib.util.spec_from_file_location(
    "mcp_server",
    "03_mcp_server.py"
)

mcp_server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mcp_server)


# ==========================================
# USER QUESTION
# ==========================================

question = "Why is payment-service failing?"


print("\n===============================")
print("USER QUESTION")
print("===============================")

print(question)


# ==========================================
# AI DECIDES IT NEEDS CURRENT INFORMATION
# ==========================================

print("\n===============================")
print("LLM DECISION")
print("===============================")

print("I need current Kubernetes pod information.")


# ==========================================
# MCP TOOL CALL #1
# ==========================================

print("\n===============================")
print("MCP TOOL CALL")
print("===============================")

print("get_pods()")

pods = mcp_server.get_pods()


print("\n===============================")
print("TOOL RESULT")
print("===============================")

print(pods)


# ==========================================
# AI ANALYZES RESULT
# ==========================================

if "CrashLoopBackOff" in pods:

    print("\n===============================")
    print("LLM DECISION")
    print("===============================")

    print("A pod is crashing. I need its logs.")


    # ======================================
    # MCP TOOL CALL #2
    # ======================================

    print("\n===============================")
    print("MCP TOOL CALL")
    print("===============================")

    print('get_logs("payment-service-xyz")')

    logs = mcp_server.get_logs("payment-service-xyz")


    print("\n===============================")
    print("TOOL RESULT")
    print("===============================")

    print(logs)


    # ======================================
    # FINAL ANSWER
    # ======================================

    print("\n===============================")
    print("FINAL ANSWER")
    print("===============================")

    print("""
The current payment-service pod
payment-service-xyz is in CrashLoopBackOff.

The pod logs show:

    database connection refused

The service is currently failing because
it cannot connect to its PostgreSQL database.
""")
