from chatbot import AIChatBot


def print_header():
    print("=" * 60)
    print("🤖 Simple AI Chat Assistant (Gemini)")
    print("Type 'exit' to quit")
    print("=" * 60)


def main():
    print_header()

    bot = AIChatBot()

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if user_input.lower() == "exit":
                print("\n👋 Goodbye!")
                break

            if user_input == "":
                print("⚠ Please enter a message.")
                continue

            print("\n🤖 AI is thinking...\n")

            response = bot.get_response(user_input)

            print("AI:", response)

        except KeyboardInterrupt:
            print("\nProgram terminated.")
            break

        except Exception as e:
            print("\nError:", e)


if __name__ == "__main__":
    main()