import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
import openai
import os
from dotenv import load_dotenv
import pandas as pd

load_dotenv()
news_api_key = os.getenv("NEWS_API_KEY")




def make_api_request(category = "technology"):
    # Base URL without the hardcoded API key
    base_url = f"https://newsapi.org/v2/top-headlines"

    # 1. Structure parameters cleanly
    query_params = {
        "country": "us",
        "category": category,
        "apiKey": news_api_key
    }

    # 2. Add secure authorization and browser headers
    custom_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        # 3. Use a session block to maintain a stable network socket
        with requests.Session() as session:
            response = session.get(base_url, params=query_params, headers=custom_headers)

            if response.status_code == 200:
                data = response.json()
                articles = data.get("articles", [])
                
                if not articles:
                    print(f"No articles found for category: {category}")
                    return None


                df = pd.DataFrame(articles)
                if 'title' not in df.columns:
                    print("The API changed its structure. 'title' is missing.")
                    return None
                
                top_five_titles = df['title'].head().tolist()

                return top_five_titles

            else:
                print(f"Server responded with status code: {response.status_code}")
                return None

    except requests.exceptions.ConnectionError as ce:
        print(f"Network Connection Error (10054 prevention triggered): {ce}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None


def recognize_speech():
    # converting speech to text here
    recognizer = sr.Recognizer()

    while True:
        with sr.Microphone() as source:
            print("Speak now...")

            audio = recognizer.listen(source, 2, 3)

            try:
                taking_text = recognizer.recognize_google(audio)
                print(f"\t({taking_text})")
                return taking_text
            except sr.UnknownValueError as er:
                print("Couldn't understand", er)
            except sr.RequestError as e:
                print("Could not request results from Google Speech Recognition service; {0}".format(e))


def actions_by_speech(txt_to_command):
    # Ensure the text is lowercased once to prevent matching errors
    command = txt_to_command.lower()

    # 1. Opening Specific Sites
    if command.startswith("open"):
        if "youtube" in command:
            speaking_actions("Opening Youtube")
            webbrowser.open("https://www.youtube.com")
        elif "facebook" in command:
            speaking_actions("Opening Facebook")
            webbrowser.open("https://www.facebook.com")
        elif "linkedin" in command:
            speaking_actions("Opening Linkedin")
            webbrowser.open("https://www.linkedin.com")
        elif "wikipedia" in command:
            speaking_actions("Opening Wikipedia")
            webbrowser.open("https://www.wikipedia.com")

        # ❌ REMOVED RECURSION CALLS FROM HERE
        # Instead of calling recognize_speech() inside this if-statement,
        # we let the function end. The main loop will handle the next listen.

    # 2. Fetching the News (Fixed Matching Logic)
    elif "news" in command:
        # base_url = f"https://newsapi.org/v2/top-headlines?country=in&category=science&apiKey={news_api_key}"
        if "business" in command:
            topic_list = make_api_request("business")
        elif "sports" in command:
            topic_list = make_api_request("sports")
        elif "science" in command:
            topic_list = make_api_request("science")
        else:
            speaking_actions("Which news category would you like to hear?")
            return

        if topic_list:
            for title in topic_list:
                speaking_actions(title)
        else:
            speaking_actions("I encountered an error fetching the news.")

    # 3. Fallback to OpenAI (Fixed Variable Passing)
    else:
        client = openai.OpenAI()
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant named Prime."},
                {"role": "user", "content": txt_to_command}  # <-- Passes your real voice command
            ]
        )
        ai_response = completion.choices[0].message.content
        print(ai_response)
        speaking_actions(ai_response)


def speaking_actions(txt_to_speec):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.say(txt_to_speec)
    engine.runAndWait()


# ✅ THE CLEAN ITERATIVE MAIN LOOP
if __name__ == "__main__":
    print("Prime Assistant initialized. Awaiting wake word...")

    while True:
        # Listen for the initial wake word
        wake_word = recognize_speech()

        if wake_word and ("prime" in wake_word.lower() or "hey prime" in wake_word.lower()):
            print("Hey There! What do you want me to do?")
            speaking_actions("Hey There! What do you want me to do?")

            # Catch the actual action command
            user_command = recognize_speech()

            if user_command:
                # Run the action. When this function ends, the loop restarts automatically!
                actions_by_speech(user_command)