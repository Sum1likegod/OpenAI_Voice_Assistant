# 🎙️ Prime: Voice-Activated AI Assistant

Prime is a Python-based virtual assistant designed to automate web browsing, fetch real-time news via APIs, and generate conversational responses using OpenAI's GPT-3.5 model. 

## 🚀 Features
* **Voice Recognition:** Uses Google's Speech Recognition engine to convert user audio into actionable text commands.
* **Text-to-Speech:** Provides audible feedback and reads out news headlines using `pyttsx3`.
* **Dynamic Web Navigation:** Automatically opens popular websites (YouTube, LinkedIn, Wikipedia) based on voice triggers.
* **Real-Time News Fetching:** Integrates with the `NewsAPI` to fetch and read the top 5 headlines for specific categories (Business, Sports, Science).
* **AI Conversations:** Leverages the `OpenAI API` to answer general queries and generate creative text when a specific command is not recognized.

## 🛠️ Technologies & Libraries Used
* **Python 3.x**
* `speech_recognition` (Audio input processing)
* `pyttsx3` (Audio output processing)
* `requests` (HTTP requests for NewsAPI)
* `openai` (GPT-3.5 Integration)
* `webbrowser` (OS-level browser control)

## ⚙️ Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YourUsername/Prime-Virtual-Assistant.git](https://github.com/YourUsername/Prime-Virtual-Assistant.git)