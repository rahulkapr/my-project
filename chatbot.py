from openai import OpenAI

# 🔑 Step 1: Setup client (PUT YOUR NEW API KEY HERE)
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "My Chatbot"
    }
)

# 🧠 Step 2: Store conversation history
messages = [
    {"role": "system", "content": "You are a helpful AI assistant."}
]

print("🤖 Chatbot started! Type 'exit' to stop.\n")

# 🔁 Step 3: Chat loop
while True:
    user_input = input("You: ")

    # ❌ Exit condition
    if user_input.lower() == "exit":
        print("Bot: Goodbye 👋")
        break

    # ➕ Add user message
    messages.append({"role": "user", "content": user_input})

    try:
        # 🤖 Step 4: Get AI response
        response = client.chat.completions.create(
            model="deepseek/deepseek-chat",
            messages=messages
        )

        # 📥 Extract reply safely
        bot_reply = response.choices[0].message.content.strip()

        # 🖨️ Print response
        print("Bot:", bot_reply)

        # ➕ Save bot reply
        messages.append({"role": "assistant", "content": bot_reply})

    except Exception as e:
        print("❌ Error:", e)