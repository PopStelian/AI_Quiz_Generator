🎓 AI Quiz Generator
I built this tool because I wanted a faster way to study for exams. Instead of reading dozens of pages and trying to guess what's important, this app takes any academic PDF and creates a 5-question quiz for you. It's a great way to practice Active Recall without spending hours writing your own questions.

✨ What it does
Reads your PDFs: Just upload a course file (OS, Math, History, etc.).

Generates Questions: It uses the Llama 3.1 model to find the most important concepts.

Self-Testing: You get the questions first, and the answers are hidden in parentheses at the end so you don't cheat!

Fast Backend: It's built on FastAPI, so it's snappy and handles file uploads easily.

🛠️ The Tech Behind It
Python & FastAPI: For the backend logic.

Groq Cloud API: That's the "brain" of the app.

PyPDF2: To pull the text out of those PDF files.

Dotenv: To keep my API keys safe and private.

🚀 How to get it running
Clone the project: git clone https://github.com/PopStelian/AI_Quiz_Generator.git

Install the requirements: pip install -r requirements.txt

The Secret Key: Create a file named .env in the folder and add your key: GROQ_API_KEY=your_key_here.

Start the server: uvicorn main:app --reload

Go to: http://127.0.0.1:8000/docs, upload your PDF, and start testing yourself!
