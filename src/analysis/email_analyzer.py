
import requests
from src.gmail.gmail_service import (
    get_recent_emails,
    get_email_details
)

from src.database.database import save_email_analysis
# --------------------------------------------------
# Ollama Configuration
# --------------------------------------------------

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


# --------------------------------------------------
# 1. Analyze Email Importance
# --------------------------------------------------

def analyze_email_importance(email):

    prompt = f"""
You are an intelligent email analysis assistant.

Analyze the following email and classify its importance.

EMAIL:
Sender: {email.get("sender", "Unknown")}
Subject: {email.get("subject", "No Subject")}
Body: {email.get("body", "")}

Classify the email into exactly one category:

High:
Important work requests, critical issues, deadlines,
manager communications, or important business matters.

Medium:
Normal work updates, general communications,
meeting information, or routine requests.

Low:
Newsletters, promotions, advertisements,
and non-essential notifications.

Return only one word:
High, Medium, or Low.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        importance = result.get("response", "").strip()

        importance = importance.splitlines()[0].strip()
        importance = importance.replace(".", "")

        valid_categories = ["High", "Medium", "Low"]

        if importance not in valid_categories:
            return "Unknown"

        return importance

    except requests.exceptions.RequestException as error:

        print("Ollama connection error:", error)

        return "Unknown"


# --------------------------------------------------
# 2. Detect Email Urgency
# --------------------------------------------------

def detect_email_urgency(email):

    prompt = f"""
You are an intelligent email urgency detection assistant.

Analyze the following email and determine how urgently
the recipient needs to take action.

EMAIL:
Sender: {email.get("sender", "Unknown")}
Subject: {email.get("subject", "No Subject")}
Body: {email.get("body", "")}

Classify urgency into exactly one category:

High:
Requires immediate attention.
Examples: production outage, critical deadline,
security incident, urgent request.

Medium:
Requires attention soon, but not immediately.
Examples: upcoming meeting, pending work,
near-term deadline.

Low:
No immediate action required.
Examples: newsletters, general announcements,
informational updates.

Consider the actual content and deadlines.
Do not classify an email as urgent just because its
subject contains the word "urgent".

Return only one word:
High, Medium, or Low.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        urgency = result.get("response", "").strip()

        urgency = urgency.splitlines()[0].strip()
        urgency = urgency.replace(".", "")

        valid_categories = ["High", "Medium", "Low"]

        if urgency not in valid_categories:
            return "Unknown"

        return urgency

    except requests.exceptions.RequestException as error:

        print("Ollama connection error:", error)

        return "Unknown"


# --------------------------------------------------
# Test Email Importance Analyzer
# --------------------------------------------------

# --------------------------------------------------
# 3. Summarize Email
# --------------------------------------------------

def summarize_email(email):

    prompt = f"""
You are an intelligent email summarization assistant.

Summarize the following email.

EMAIL:
Sender: {email.get("sender", "Unknown")}
Subject: {email.get("subject", "No Subject")}
Body: {email.get("body", "")}

Instructions:

1. Identify the main purpose of the email.
2. Include important information and deadlines.
3. Mention important requests or decisions.
4. Keep the summary short and clear.
5. Do not invent information.
6. Use only the information provided in the email.
7. Write the summary in 2-4 sentences.

Return only the summary.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2
        }
    }

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        summary = result.get("response", "").strip()

        if not summary:
            return "Summary could not be generated."

        return summary

    except requests.exceptions.RequestException as error:

        print("Ollama connection error:", error)

        return "Summary could not be generated."


# --------------------------------------------------
# 4. Extract Email Action Items
# --------------------------------------------------

def extract_action_items(email):

    prompt = f"""
You are an email action item extraction assistant.

Read the email and identify specific tasks that
the recipient is expected to perform.

EMAIL:
Sender: {email.get("sender", "Unknown")}
Subject: {email.get("subject", "No Subject")}
Body: {email.get("body", "")}

Instructions:
1. Extract only actions explicitly requested or clearly implied.
2. Do not invent tasks.
3. Include deadlines when mentioned.
4. If no action is required, return: None

Return each action item on a separate line.
Do not include explanations.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0}
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        output = result.get("response", "").strip()

        if not output or output.lower() == "none":
            return []

        action_items = []

        for line in output.splitlines():
            item = line.strip().lstrip("-*•0123456789. ")

            if item and item.lower() != "none":
                action_items.append(item)

        return action_items

    except requests.exceptions.RequestException as error:
        print("Ollama connection error:", error)
        return []


# --------------------------------------------------
# 5. Detect Whether Email Requires a Reply
# --------------------------------------------------

def detect_reply_requirement(email):

    prompt = f"""
You are an intelligent email analysis assistant.

Determine whether the recipient needs to reply to
the following email.

EMAIL:
Sender: {email.get("sender", "Unknown")}
Subject: {email.get("subject", "No Subject")}
Body: {email.get("body", "")}

Consider:
- Direct questions.
- Requests for information.
- Requests for confirmation.
- Requests for approval.
- Meeting invitations requiring an RSVP.

Do not assume every email requires a reply.

Return exactly one word:
Yes or No.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0}
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        output = result.get("response", "").strip()

        answer = output.splitlines()[0].strip().lower()
        answer = answer.replace(".", "")

        if answer == "yes":
            return True

        if answer == "no":
            return False

        return None

    except requests.exceptions.RequestException as error:
        print("Ollama connection error:", error)
        return None


# --------------------------------------------------
# 6. Complete Email Analysis
# --------------------------------------------------

def analyze_email(email):

    analysis = {

        "email_id": email.get("id", "Unknown"),

        "sender": email.get("sender", "Unknown"),

        "subject": email.get("subject", "No Subject"),

        "importance": analyze_email_importance(email),

        "urgency": detect_email_urgency(email),

        "summary": summarize_email(email),

        "action_items": extract_action_items(email),

        "requires_reply": detect_reply_requirement(email)

    }

    return analysis


# --------------------------------------------------
# 7. Analyze Multiple Gmail Emails
# --------------------------------------------------

def analyze_multiple_emails(max_results=3):

    # Retrieve recent emails from Gmail
    emails = get_recent_emails(max_results=max_results)

    analyzed_emails = []

    print("\nTotal emails retrieved:", len(emails))

    for index, email in enumerate(emails, start=1):

        print("\nProcessing Email", index)
        print("-" * 50)

        try:

            # Retrieve complete email details
            full_email = get_email_details(email["id"])

            # Perform AI analysis
            analysis = analyze_email(full_email)

            if analysis is not None:

                # Save analysis into SQLite
                save_status = save_email_analysis(analysis)

                analyzed_emails.append(analysis)

                print("Subject:", analysis["subject"])
                print("Importance:", analysis["importance"])
                print("Urgency:", analysis["urgency"])

                if save_status:
                    print("Database Status: Saved")
                else:
                    print("Database Status: Failed")

                print("Status: Completed")

            else:

                print("Status: Analysis Failed")

        except Exception as error:

            print("Failed to analyze email:", email.get("subject"))
            print("Error:", error)

    return analyzed_emails

# --------------------------------------------------
# Test Multiple Email Processing
# --------------------------------------------------

if __name__ == "__main__":

    try:

        print("\nGmail Intelligent Email Assistant")
        print("=" * 60)

        # Analyze three recent emails
        results = analyze_multiple_emails(max_results=1)

        # Display consolidated results
        print("\n\nMULTIPLE EMAIL ANALYSIS REPORT")
        print("=" * 60)

        print("Successfully analyzed:", len(results))

        for index, email in enumerate(results, start=1):

            print(f"\nEmail {index}")
            print("-" * 50)

            print("Sender:", email["sender"])
            print("Subject:", email["subject"])
            print("Importance:", email["importance"])
            print("Urgency:", email["urgency"])

            print("\nSummary:")
            print(email["summary"])

            print("\nAction Items:")

            if email["action_items"]:

                for item in email["action_items"]:
                    print("-", item)

            else:
                print("No action items.")

            print("Requires Reply:", email["requires_reply"])

        print("\n" + "=" * 60)
        print("Multiple email analysis completed.")

    except Exception as error:

        print("\nMultiple email processing failed.")
        print("Error:", error)
