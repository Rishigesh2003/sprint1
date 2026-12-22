from dotenv import load_dotenv
import anthropic


def ask_claude(question, system_prompt):
    client = anthropic.Anthropic()

    try:
        message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=300,
            system=system_prompt,
            messages=[
                {"role": "user", "content": question}
            ])

        reply = ""
        for block in message.content:
            if block.type == "text":
                reply += block.text

        total = message.usage.input_tokens + message.usage.output_tokens
        return reply, total

    except anthropic.AuthenticationError:
        print("Bad API key. Check your .env file.")
        return None, "auth"
    except anthropic.APIConnectionError:
        print("Couldn't reach the API. Check your internet.")
        return None, "network"
    except anthropic.APIStatusError as e:
        print("API error, status:", e.status_code)
        return None, "api"


def main():
    load_dotenv()

    prompt = """You are a support agent for CloudNest, a file storage app
with monthly and yearly subscriptions.

Write a reply to the customer's message.

Rules:
- Keep it under 80 words.
- Use a warm, calm tone, even if the customer is upset.
- Sign off as "The CloudNest Support Team".
- Never promise refunds."""


    prompts = [prompt, "Reply to the customer."]
    messages = ["I was charged twice this month and I'm really annoyed.", "How do I reset my password? The link isn't working.", "It would be great if you added dark mode."]
    
    for p in prompts:
        for m in messages:
            if reply is None:
                continue
            reply, token = ask_claude(m,p)
            print(reply)


main()