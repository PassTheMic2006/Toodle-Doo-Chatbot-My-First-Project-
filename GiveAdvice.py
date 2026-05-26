def handle_GiveAdvice(user_text):

    user_text = user_text.lower()

    advice_data = {
        "procrastination": [
        "Getting started is the hardest part. I suggest brainstorming for five minutes, "
        + "write down any idea that you can think of, and start with that.",
        'Try the "Pomodoro Technique"!' + " Try doing 20-25 minutes of work, and then take a break for 5 minutes."
        + " That way you'll get your stuff done but won't be exhausted by the end of it."
        ],
        "overwhelmed": [
            "Stand up if you're not standing right now, and take a deep breath. "
            + "Your work will be there when you get back.",
            "Can you break your work up into smaller parts? If so, do the parts in an order where "
            + "they start off easy, leading up to the harder portions so you're ready for it."
        ],

        "stress": [
            "If you've got backgroud noise going, pause it. Ground yourself, you may be feeling overstimulated."
            + " Sit there for as long as you need to. It might be better to just listen to nature for a bit.",
            "What have you done so far? Think about that, and whatever it is, pat yourself on the back for it!"
            + " Even if it's just you waking up in the morning. Write it down, read it out, and give yourself grace."
        ]
    }

    for key in advice_data:
        if key in user_text:
            tips = "\n".join([f"- {tip}" for tip in advice_data[key]])
            return (f"Here’s something that might help:\n\n{tips}\n\n"
                    "Your best bet though is to talk it out with someone else you trust."
                    + " Don't just take my word for it!" +
                    "\n\nLet me know if there's anything else I can help you with!" +
                         " Or type 'quit' to quit.")
    return ("I can definitely help with advice! What's the main struggle right now?\n"
            "(e.g., Procrastination, Stress, or feeling Overwhelmed?)")