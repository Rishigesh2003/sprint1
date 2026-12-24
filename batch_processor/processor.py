from dotenv import load_dotenv
import anthropic
import json
import os


def load_tickets(path):
    tickets = []
    with open(path, "r") as file:
        for line in file:
            save = line.strip()
            if len(save) != 0:
                tickets.append(save)
    return tickets


def save_file(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def classify_ticket(ticket):
    client = anthropic.Anthropic()

    try:
        message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=600,
            system=""" 
You are a support agent for CloudNest, a file storage app
with monthly and yearly subscriptions.

Write a reply to the customer's message.

Rules:
- Keep it under 80 words.
- Use a warm, calm tone, even if the customer is upset.
- Sign off as "The CloudNest Support Team".
- Never promise refunds.

Strict Rules:
- You should choose a category from these for each support ticket: billing, technical, account, feature_request, other
- Choose an urgency from: low, medium and high. for instance if a customer needs immediate support choose high as the urgency, and if 
the customer needs help with a technical support or a minor bug in our application, choose medium or low depending on how the tone and serious the issue is.
- and your reply needs to be only given in a JSON format with nothing else extra but ONLY the JSON code, it should contain category, urgency and the reply
 you give to the user in the format example given below VERY STRITCYLY
{"category": "...", "urgency": "...", "reply": "..."}
""",
            messages=[
                {"role": "user", "content": ticket}
            ])

        try:
            reply = ""
            for block in message.content:
                if block.type == "text":
                    reply += block.text

            data = json.loads(reply)
            total = message.usage.input_tokens + message.usage.output_tokens

            data["category"] = str(data.get("category", "")).strip().lower().strip(".")
            data["urgency"] = str(data.get("urgency", "")).strip().lower().strip(".")
            data["reply"] = str(data.get("reply", "")).strip()
            data["ticket"] = ticket
            
            allowed = {"billing", "technical", "account", "feature_request", "other"}
            if data.get("category") not in allowed:
                data["category"] = "other"
            
            allowed_urgency = {"low", "medium", "high"}
            if data.get("urgency") not in allowed_urgency:
                data["urgency"] = "medium"
            return data, total

        except json.JSONDecodeError:
            return None, "parse"

    except anthropic.AuthenticationError:
        print("Bad API key. Check your .env file.")
        return None, "auth"
    except anthropic.APIConnectionError:
        print("Couldn't reach the API. Check your internet.")
        return None, "network"
    except anthropic.APIStatusError as e:
        print("API error, status:", e.status_code)
        return None, "api"


def count_by(results, key):
    counts = {}
    for result in results:
        value = result[key]
        if value in counts:
            counts[value] += 1
        else:
            counts[value] = 1
    return counts



def main():
    load_dotenv()
    path = "tickets.txt"
    filename = "results.json"
    tickets = load_tickets(path)
    total_tokens = 0 

    results = []
    print(f"Processing {len(tickets)} tickets...")

    count = 0
    for ticket in tickets:
        count += 1
        reply, token = classify_ticket(ticket)
        if reply is None:
            print(f"{count}/{len(tickets)} Ticket failed: {token} error")
        else:
            print(f"{count}/{len(tickets)} {reply['category']} ({reply['urgency']})")
            results.append(reply)
            total_tokens += token
    save_file(filename, results)

    print("=== Summary ===")
    print(f"Processed: {len(results)} of {len(tickets)}")

    category1 = count_by(results, "category")
    parts = []
    for name, number in category1.items():
        parts.append(f"{name} {number}")
    print("By category: ", ", ".join(parts))

    urgency1 = count_by(results, "urgency")
    parts2 = []
    for name, number in urgency1.items():
        parts2.append(f"{name} {number}")
    print("By urgency: ", ", ".join(parts2))

    print(f"Total token used: {total_tokens}")
    print(f"Results saved to {filename}")

main()