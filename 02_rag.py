from pathlib import Path

# -----------------------------------------
# STEP 1: Load our private company document
# -----------------------------------------

RUNBOOK_PATH = Path("knowledge/production_runbook.txt")

runbook = RUNBOOK_PATH.read_text()


# -----------------------------------------
# STEP 2: Simulate retrieval
# -----------------------------------------

def retrieve_context(question):
    """
    Search our internal runbook for information
    related to the student's question.
    """

    question = question.lower()

    if "500" in question or "failing" in question:
        return """
Common Incident:
Payment service returns HTTP 500 when
DB_HOST is configured incorrectly.

Troubleshooting procedure:
1. Check payment-service pod status.
2. Check application logs.
3. Verify DB_HOST.
4. Test connectivity to PostgreSQL.
5. Check Kubernetes Secret payment-db-secret.
"""

    if "database" in question:
        return """
Database:
PostgreSQL

Database Host:
payments-prod.internal
"""

    return runbook


# -----------------------------------------
# STEP 3: Student asks a question
# -----------------------------------------

question = "Why is payment-service returning HTTP 500?"


print("\n===============================")
print("USER QUESTION")
print("===============================")

print(question)


# -----------------------------------------
# STEP 4: Retrieve company information
# -----------------------------------------

context = retrieve_context(question)


print("\n===============================")
print("RAG RETRIEVAL")
print("===============================")

print(context)


# -----------------------------------------
# STEP 5: Show augmented prompt
# -----------------------------------------

print("\n===============================")
print("AUGMENTED CONTEXT")
print("===============================")

print("Question:")
print(question)

print("\nRetrieved company knowledge:")
print(context)


# -----------------------------------------
# STEP 6: Generate answer
# -----------------------------------------

print("\n===============================")
print("RAG ANSWER")
print("===============================")

print("""
According to the JumpToTech production runbook,
payment-service can return HTTP 500 when DB_HOST
is configured incorrectly.

Recommended checks:

1. Verify DB_HOST.
2. Check application logs.
3. Test PostgreSQL connectivity.
4. Check payment-db-secret.
""")
