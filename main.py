import os
import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
import openai
from dotenv import load_dotenv

text = ' '
load_dotenv()
news_api_key = os.getenv("NEWS_API_KEY")

def make_api_request(url, headers=None):
    try:
        response = requests.get(url, headers=headers)
        article_list = []
        if response.status_code == 200:
            data = response.json()
            for i, article in enumerate(data["articles"]):
                article_list.append(article["title"])
                if i == 5:
                    return article_list

        else:
            print("Error:", response.status_code)
    except requests.exceptions.RequestException as e:
        print("Error:", e)
        return None


def recognize_speech(taking_text):
    # converting speech to text here
    recognizer = sr.Recognizer()
    
    while True:
        with sr.Microphone() as source:
            print("Speak now...")
            
            audio = recognizer.listen(source, 1, 2)

            try:
                taking_text = recognizer.recognize_google(audio)
                print(f"\t({taking_text})")
                return taking_text
            except sr.UnknownValueError as er:
                print("Couldn't understand", er)
            except sr.RequestError as e:
                print("Could not request results from Google Speech Recognition service; {0}".format(e))


def actions_by_speech(txt_to_command):
    #opening any specific Sites

    if txt_to_command.startswith("open"):
        if txt_to_command.lower() == "open youtube":
            url = "https://www.youtube.com"
            speaking_actions("Opening YouTube")
            webbrowser.open(url)
            new_comm = recognize_speech(text)
            actions_by_speech(new_comm)
        elif txt_to_command.lower() == "open facebook":
            url = "https://www.facebook.com"
            speaking_actions("Opening Facebook")
            webbrowser.open(url)
            new_comm = recognize_speech(text)
            actions_by_speech(new_comm)
        elif txt_to_command.lower() == "open linkedin":
            url = "https://www.linkedin.com"
            speaking_actions("Opening LinkedIN")
            webbrowser.open(url)
            new_comm = recognize_speech(text)
            actions_by_speech(new_comm)
        elif txt_to_command.lower() == "open wikipedia":
            url = "https://www.wikipedia.com"
            speaking_actions("Opening Wikipedia")
            webbrowser.open(url)
            new_comm = recognize_speech(text)
            actions_by_speech(new_comm)
    #       opening some websites here
    elif txt_to_command.find("news")+1:
        if txt_to_command.find("business")+1:
            url_n = "https://newsapi.org/v2/top-headlines?country=in&category=business&apiKey=news_api_key"
            topic_list = make_api_request(url_n)
            for i in topic_list:
                speaking_actions(i)
            next_comm = recognize_speech(text)
            actions_by_speech(next_comm)
        elif txt_to_command.find("sports")+1:
            url_n = "https://newsapi.org/v2/top-headlines?country=in&category=sports&apiKey=news_api_key"
            topic_list = make_api_request(url_n)
            for i in topic_list:
                speaking_actions(i)
            next_comm = recognize_speech(text)
            actions_by_speech(next_comm)
        elif txt_to_command.find("science")+1:
            url_n = "https://newsapi.org/v2/top-headlines?country=in&category=science&apiKey=news_api_key"
            topic_list = make_api_request(url_n)
            for i in topic_list:
                speaking_actions(i)
            next_comm = recognize_speech(text)
            actions_by_speech(next_comm)
#           giving some news info but only titles
    else:
        client = openai.OpenAI()

        # The Fixed OpenAI Call
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful virtual assistant named Prime."},
                {
                    "role": "user",
                    "content": txt_to_command  # <--- Now it passes what you actually said!
                }
            ]
        )

        # Get the AI's response and make Prime speak it out loud!
        ai_response = completion.choices[0].message.content
        print(ai_response)
        speaking_actions(ai_response)

#     Giving the command to the AI which can handle any request


def speaking_actions(txt_to_speec):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')      
    engine.setProperty('voice', voices[1].id)
    engine.say(txt_to_speec)
    engine.runAndWait()


if __name__ == "__main__":
    first_sentence = recognize_speech(text)
    
    if first_sentence.lower() == "prime" or first_sentence.startswith("hey prime") or first_sentence.lower() == "hey prime" or first_sentence.startswith("prime"):
        print("Hey There! What you want me to do?")
        speaking_actions("Hey There! What you want me to do? ")
        
        checking_txt = recognize_speech(text)
        actions_by_speech(checking_txt)
        
        print("Sorry Restart the assistant")
        speaking_actions("Sorry Restart the assistant")
