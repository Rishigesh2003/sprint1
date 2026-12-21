from dotenv import load_dotenv
import anthropic


def ask_claude(question):

    client = anthropic.Anthropic()

    try:
        message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=300,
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
    while True:
        question = input("Question? (/quit) to quit: ").strip()
        if len(question) == 0:
            print("Input is Empty")
        elif question == "/quit":
            print("Thank you, GoodBye!")
            break
        else:
            reply, tokens = ask_claude(question)

            if reply is None:
                continue
            
            print(f"Reply: {reply}")
            print()
            print(f"Tokens used in total: {tokens}")

main()



