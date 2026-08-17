# ==========================================
# SIMULATED MCP DEVOPS SERVER
# ==========================================
#
# In a real environment these functions
# could communicate with Kubernetes, AWS,
# databases, monitoring systems, etc.
#
# For this first lab we simulate the data.


def get_pods():
    """
    Return the current state of payment-service pods.
    """

    return """
NAME                        STATUS
payment-service-abc         Running
payment-service-def         Running
payment-service-xyz         CrashLoopBackOff
"""


def get_logs(pod):
    """
    Return logs for a specific pod.
    """

    if pod == "payment-service-xyz":
        return """
ERROR:
connection to payments-prod.internal:5432 failed

FATAL:
database connection refused
"""

    return "No errors found."


def get_deployment(service):
    """
    Return deployment information.
    """

    if service == "payment-service":
        return """
Deployment: payment-service
Replicas: 3
Ready: 2
Unavailable: 1
Image: payment-service:v17
"""

    return "Deployment not found."


# ------------------------------------------
# Test our tools
# ------------------------------------------

if __name__ == "__main__":

    print("\n===============================")
    print("MCP SERVER - AVAILABLE TOOLS")
    print("===============================")

    print("""
1. get_pods()
2. get_logs(pod)
3. get_deployment(service)
""")

    print("===============================")
    print("TEST: get_pods()")
    print("===============================")

    print(get_pods())
