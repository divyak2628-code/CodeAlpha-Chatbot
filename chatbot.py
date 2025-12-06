import re
import random
import datetime
import time

# ----------- Color Codes -----------
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RED = "\033[91m"
RESET = "\033[0m"

# ----------- Chatbot Intents -----------
INTENTS = {
    r'\b(hi|hello|hey|hiya|helo)\b': [
        "Hello! 😊",
        "Hey! How can I help you?",
        "Hi there!"
    ],
    r'\b(how are you|how r u|how are u)\b': [
        "I'm doing great! Thanks for asking 😊",
        "I'm fine, what about you?",
        "Feeling awesome today!"
    ],
    r'\b(what.*name|who are you)\b': [
        "I'm Divya's Python Chatbot 🤖",
        "You can call me ChatMate!"
    ],
    r'\b(thank you|thanks|thx)\b': [
        "You're welcome! 😊",
        "Anytime!",
        "Glad I could help!"
    ],
    r'\b(joke|tell me something funny)\b': [
        "Why don’t programmers like nature? Too many bugs! 🐞",
        "I would tell you a UDP joke, but you might not get it 😄",
        "Why was the computer cold? It forgot to close its Windows! 😂"
    ],
    r'\b(time)\b': [
        f"The time now is {datetime.datetime.now().strftime('%I:%M %p')} ⏰"
    ],
    r'\b(date|day|today)\b': [
        f"Today's date is {datetime.datetime.now().strftime('%d-%m-%Y')} 📅"
    ],
    r'\b(weather)\b': [
        "I can't check live weather yet, but it looks like a great day! 🌤️"
    ],
    r'\b(help|what can you do|commands)\b': [
        "I can reply to greetings, tell jokes, show time & date, and chat with you!",
        "Try typing: hello, joke, time, date, bye, how are you"
    ]
}

# Fallback replies
FALLBACKS = [
    "I'm not sure I understand 🤔",
    "Can you rephrase that?",
    "I'm still learning, try something simple!",
    "Hmm… I didn’t get that."
]

EXIT_WORDS = {"bye", "exit", "quit", "goodbye"}

TRANSCRIPT_FILE = "chat_transcript.txt"


# ----------- Helper Functions -----------
def clean(text: str) -> str:
    """Lowercase and clean punctuation."""
    return re.sub(r'[^\w\s]', ' ', text).lower().strip()


def get_reply(user_input: str) -> str:
    """Match input with intents using regex."""
    cleaned = clean(user_input)

    for pattern, replies in INTENTS.items():
        if re.search(pattern, cleaned):
            return random.choice(replies)

    return random.choice(FALLBACKS)


def save_transcript(lines: list):
    """Save chat with timestamp."""
    with open(TRANSCRIPT_FILE, "a", encoding="utf-8") as f:
        f.write("\n-----------------------------\n")
        f.write(f"Chat Session: {datetime.datetime.now()}\n")
        f.write("-----------------------------\n")
        for line in lines:
            f.write(line + "\n")


# ----------- Main Chat Loop -----------
def chatbot():
    print(CYAN + "🤖 ChatMate: Hi! I'm your improved chatbot! (type 'help' or 'bye')" + RESET)
    transcript = []

    while True:
        user = input(YELLOW + "You: " + RESET).strip()

        if not user:
            print(GREEN + "ChatMate: Please type something 😊" + RESET)
            continue

        transcript.append(f"You: {user}")

        cleaned = clean(user)
        if any(word in cleaned.split() for word in EXIT_WORDS):
            print(RED + "ChatMate: Are you sure you want to exit? (yes/no)" + RESET)
            confirm = input("You: ").strip().lower()

            if confirm in ("yes", "y"):
                print(GREEN + "ChatMate: Goodbye! Chat saved 💾" + RESET)
                transcript.append("ChatMate: Goodbye!")
                save_transcript(transcript)
                break
            else:
                print(CYAN + "ChatMate: Okay, let's continue chatting! 🤗" + RESET)
                continue

        reply = get_reply(user)
        print(GREEN + f"ChatMate: {reply}" + RESET)
        transcript.append(f"ChatMate: {reply}")


# ----------- Run Chatbot -----------
if __name__ == "__main__":
    chatbot()
