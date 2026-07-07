# ============================================================
#  CodeAlpha Internship – Task 4: Basic Chatbot
#  Project Title : Rule-Based Chatbot using Python
#  Description   : A beginner-friendly, rule-based chatbot
#                  that responds to predefined user inputs
#                  using if-elif statements, functions,
#                  loops, and standard input/output.
# ============================================================


# ─────────────────────────────────────────────────────────────
# SECTION 1 – RESPONSE ENGINE
# ─────────────────────────────────────────────────────────────

def get_response(user_input):
    """
    Match the user's message against predefined rules and
    return the appropriate chatbot reply.

    Parameters:
        user_input (str): Already-lowercased, stripped text
                          from the user.

    Returns:
        str  : The chatbot's reply text.
        None : Special signal that the user typed 'bye'
               and the session should end.
    """

    # ── Core required responses ──────────────────────────────
    if user_input == "hello":
        return "Hi! 😊"

    elif user_input == "hi":
        return "Hello! 👋"

    elif user_input == "how are you":
        return "I'm fine, thanks! How about you? 😊"

    elif user_input == "what is your name":
        return "I'm a Python Chatbot. 🤖"

    elif user_input == "bye":
        # Return None so the main loop knows to exit
        return None

    # ── Extra responses (bonus features) ─────────────────────
    elif user_input in ("what can you do", "help"):
        return ("I can chat with you and answer simple questions!\n"
                "   Try: hello · hi · how are you · what is your name\n"
                "        who created you · what is python · joke · bye")

    elif user_input in ("who created you", "who made you"):
        return "I was created with Python as part of the CodeAlpha Internship! 🐍"

    elif user_input == "what is python":
        return ("Python is a popular, beginner-friendly programming "
                "language used for web development, data science, AI, "
                "and more. 🐍")

    elif user_input in ("tell me a joke", "joke"):
        return ("Why do Python programmers prefer dark mode?\n"
                "   Because light attracts bugs! 🐛😄")

    elif user_input in ("thanks", "thank you"):
        return "You're welcome! 😊"

    elif user_input in ("good morning", "morning"):
        return "Good morning! Hope you have a fantastic day! ☀️"

    elif user_input in ("good night", "night"):
        return "Good night! Sweet dreams! 🌙"

    # ── Default / unknown input ───────────────────────────────
    else:
        return ("I'm sorry, I don't understand that yet. 🤔\n"
                "   Type 'help' to see what I can respond to.")


# ─────────────────────────────────────────────────────────────
# SECTION 2 – UI HELPERS
# ─────────────────────────────────────────────────────────────

def display_welcome():
    """
    Print a formatted welcome banner when the chatbot starts.
    Gives the user a quick overview of available commands.
    """
    border = "=" * 52
    print(border)
    print("      🤖  Python Rule-Based Chatbot  🤖      ")
    print("        CodeAlpha Internship – Task 4        ")
    print(border)
    print("  💡 Try saying:")
    print("     hello · hi · how are you")
    print("     what is your name · what is python")
    print("     who created you · joke · help · bye")
    print(border)
    print()


def display_farewell(message_count):
    """
    Print a farewell banner that also summarises session stats.

    Parameters:
        message_count (int): Total messages the user sent this session.
    """
    border = "=" * 52
    print()
    print(border)
    print("  🤖 Chatbot: Goodbye! Have a great day! 👋")
    print(f"  📊 Session summary: {message_count} message(s) sent.")
    print("  🙏 Thank you for chatting with me!")
    print(border)


# ─────────────────────────────────────────────────────────────
# SECTION 3 – MAIN CHATBOT LOOP
# ─────────────────────────────────────────────────────────────

def chatbot():
    """
    Orchestrate the full chat session:
      1. Show the welcome banner.
      2. Enter an infinite loop accepting user input.
      3. Normalise input (strip whitespace, convert to lowercase).
      4. Skip empty inputs gracefully.
      5. Increment the message counter.
      6. Obtain and print the chatbot's response.
      7. Break the loop and show farewell when 'bye' is entered.
    """

    # ── Step 1: Welcome ──────────────────────────────────────
    display_welcome()

    # ── Step 2: Initialise message counter ───────────────────
    message_count = 0   # tracks how many messages the user sends

    # ── Step 3: Main chat loop ───────────────────────────────
    while True:

        # Read user input; remove surrounding whitespace
        user_input = input("You: ").strip()

        # ── Guard: ignore blank/empty input ──────────────────
        if not user_input:
            print("🤖 Chatbot: Please type something! 😊\n")
            continue   # go back to the top of the loop

        # ── Normalise: lowercase for case-insensitive matching
        user_input_lower = user_input.lower()

        # ── Increment message counter ─────────────────────────
        message_count += 1

        # ── Get chatbot response ──────────────────────────────
        response = get_response(user_input_lower)

        # ── Handle 'bye' (get_response returns None) ─────────
        if response is None:
            display_farewell(message_count)
            break   # exit the while loop → end the program

        # ── Print normal response ─────────────────────────────
        print(f"🤖 Chatbot: {response}\n")


# ─────────────────────────────────────────────────────────────
# SECTION 4 – ENTRY POINT
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # This block runs only when the script is executed directly
    # (not when it is imported as a module).
    chatbot()
