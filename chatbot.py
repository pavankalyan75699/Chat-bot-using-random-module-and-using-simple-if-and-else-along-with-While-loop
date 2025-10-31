import random

print("🤖 Hello! I'm Pavan, your friendly chatbot.")
print("Type 'bye' anytime to end the chat.\n")

user_name = ""
user_mood = ""

while True:
    user_input = input("You: ").lower()

    # --- Exit condition ---
    if user_input in ["bye", "byee", "goodbye", "see you"]:
        print(f"Pavan: Goodbye {user_name if user_name else 'friend'}! Have a great day! 👋")
        break

    # --- Greeting ---
    elif user_input in ["hi", "hello", "hey"]:
        print("Pavan: Hi there! What’s your name? 😊")
        user_name = input("You: ").strip().capitalize()
        print(f"Pavan: Nice to meet you, {user_name}! How are you feeling today?")
        user_mood = input(f"{user_name}: ").lower()

        if "good" in user_mood or "fine" in user_mood or "happy" in user_mood:
            print(f"Pavan: That’s awesome to hear, {user_name}! Keep smiling 😄")
        elif "sad" in user_mood or "bad" in user_mood or "tired" in user_mood:
            print(f"Pavan: Oh no, {user_name}! I hope things get better soon 💜")
        else:
            print(f"Pavan: I see... it’s okay to feel that way sometimes 🙂")

    # --- Jokes ---
    elif "joke" in user_input:
        jokes = [
            "Why did the Python developer go broke? Because he didn’t get arrays! 😂",
            "I told my computer I needed a break... and it said 'No problem, I’ll go to sleep!' 😴",
            "Why do programmers hate nature? It has too many bugs! 🐞"
        ]
        print("Pavan:", random.choice(jokes))
        print(f"Pavan: Did that make you laugh, {user_name}? 😄")
        feedback = input("You: ").lower()
        if "yes" in feedback or "haha" in feedback:
            print("Pavan: Yay! I’m glad you liked it! 🤗")
        else:
            print("Pavan: Aww... I’ll try a better one next time!")

    # --- Hobbies ---
    elif "hobby" in user_input:
        print(f"Pavan: I love chatting with people! What about you, {user_name}? What’s your hobby?")
        hobby = input("You: ").lower()
        print(f"Pavan: That’s cool! {hobby.capitalize()} sounds fun! Maybe you can teach me someday 😉")

    # --- Movies ---
    elif "movie" in user_input:
        print("Pavan: Oh nice! What’s your favorite movie?")
        movie = input("You: ").strip().title()
        print(f"Pavan: '{movie}' sounds interesting! I’ll have to check that out someday 🎬")

    # --- Weather ---
    elif "weather" in user_input:
        print("Pavan: I can’t check the weather, but I hope it’s sunny where you are ☀️")
        print("Pavan: Do you like rainy or sunny days more?")
        pref = input("You: ").lower()
        if "rain" in pref:
            print("Pavan: Ah, a rain lover! 🌧 Nothing beats cozy rainy vibes.")
        else:
            print("Pavan: Sunshine is the best for good vibes ☀️")

    # --- Unrecognized input ---
    else:
        responses = [
            "Pavan: Hmm, I’m not sure I understand. Can you tell me more?",
            "Pavan: Interesting... keep going!",
            "Pavan: Oh really? That’s cool! 😎"
        ]
        print(random.choice(responses))
