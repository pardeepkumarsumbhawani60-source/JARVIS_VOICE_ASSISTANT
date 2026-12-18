# JARVIS - Python Voice Assistant 🤖🎙️

JARVIS is a Python-based desktop voice assistant that listens for a wake word, understands spoken commands, and responds using text-to-speech. It combines automation, live news updates, music playback, and AI-powered answers using the **Google Gemini API (`google-genai`)**.

## ✨ Features
- **Wake-Word Detection:** Activates when you say `"Jarvis"`.
- **Voice Recognition & Speech Output:** Captures microphone audio with `speech_recognition` and responds using `pyttsx3` / `gTTS` with `pygame` audio playback.
- **AI-Powered Responses:** Uses Google's `google-genai` SDK to answer general questions intelligently.
- **Live News Updates:** Fetches current headlines using `requests` and NewsAPI.
- **Custom Music Library:** Plays songs directly via a custom `musicLibrary` module.
- **Web Automation:** Opens websites hands-free using Python's `webbrowser` module.

## 🛠️ Tech Stack
- **Language:** Python 3.12
- **Libraries & APIs:** `speech_recognition`, `pyttsx3`, `gTTS`, `pygame`, `requests`, `google-genai`, `webbrowser`

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git](https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git)
   cd YOUR-REPO-NAME
