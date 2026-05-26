import random
import requests as rq
from bs4 import BeautifulSoup

def get_random_quote():
    try:
        # Scrape SNHU
        url1 = "https://www.snhu.edu/about-us/newsroom/education/personal-growth-quotes"
        res1 = rq.get(url1, timeout=3)
        soup1 = BeautifulSoup(res1.text, 'html.parser')
        quotes1 = [tag.get_text() for tag in soup1.find_all(['p', 'li', 'h3']) if '"' in tag.get_text()]

        # Scrape Luxafor
        url2 = "https://luxafor.com/143-motivational-quotes-for-work-to-boost-your-motivation-and-inspire-success/"
        res2 = rq.get(url2, timeout=3)
        soup2 = BeautifulSoup(res2.text, 'html.parser')
        quotes2 = [tag.get_text() for tag in soup2.find_all(['p', 'li', 'h3']) if '"' in tag.get_text()]

        # Scrape Thought Catalog
        url3 = "https://thoughtcatalog.com/january-nelson/2019/07/50-powerful-lines-from-fictional-characters-that-will-speak-to-soft-hearts/"
        res3 = rq.get(url3, timeout=3)
        soup3 = BeautifulSoup(res3.text, 'html.parser')
        quotes3 = [tag.get_text() for tag in soup3.find_all(['p', 'li', 'h3']) if '"' in tag.get_text()]

        # Scrape Linearity
        url4 = "https://www.linearity.io/blog/anime-quotes/"
        res4 = rq.get(url4, timeout=3)
        soup4 = BeautifulSoup(res4.text, 'html.parser')
        quotes4 = [tag.get_text() for tag in soup4.find_all(['p', 'li', 'h3']) if '"' in tag.get_text()]

        all_quotes = quotes1 + quotes2 + quotes3 + quotes4
        return random.choice(all_quotes) if all_quotes else "Stay focused and keep pushing!"
    except:
        return "The best way to predict the future is to create it."


def handle_Motivation(user_text):
    level_1 = [
        "Take your time! You've gotten a lot done today.",
        "Small steps still lead to the finish line. Keep it up!"
    ]

    level_2 = [
        "Put down that phone, and give it your all for 20 minutes. You got this.",
        "Deep breaths now. You're almost there. No more excuses now.",
        "The best way to predict the future is to create it."
    ]

    level_3 = [
        "Lock in. Stop scrolling. Now.",
        "Success is earned, not given. Understand? Now do it!"
    ]

    response_msg = ""

    if "1" in user_text:
        response_msg = random.choice(level_1)
    elif "2" in user_text:
        response_msg = random.choice(level_2)
    elif "3" in user_text:
        response_msg = random.choice(level_3)
    else:
        return ("How much motivation do you need? I can give you a boost on a level from 1 to 3.\n")

    quote = get_random_quote()
    return (f"{response_msg}\n\nHere is a quote for you:\n{quote}"+"\n\nLet me know if there's anything else I can help you with!"
            + " Or type 'quit' to quit.")