# Interview Simulator 🎤

A Streamlit-based chatbot that simulates job interviews using OpenAI’s API.  
This project helps users practice interviews by answering AI-generated HR questions and receiving feedback with an overall performance score.

---

## 🚀 Features
- Collects personal details (name, skills, experience)
- Allows selection of position, company, and level
- Conducts a 5-question interview
- Provides AI-generated feedback and an overall score
- Option to restart the interview

---

## 🛠️ Tech Stack
- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [OpenAI API](https://platform.openai.com/)
- [streamlit-js-eval](https://pypi.org/project/streamlit-js-eval/)

---

## 📦 Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/AliAshraf04/interview-simulator.git
   cd interview-simulator
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # For Linux/Mac
   venv\Scripts\activate      # For Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

---

## ▶️ Usage

Run the app with:
```bash
streamlit run app.py
```

Then open the provided URL in your browser to start the interview.

---

## 📊 Example Flow
1. Enter personal information (Name, Skills, Experience)
2. Select role, company, and level
3. Answer AI-generated interview questions
4. Receive feedback + overall score
5. Restart if needed

---

## 🤝 Contributing
Contributions are welcome! Feel free to fork this repo and submit a pull request.

---

## 📜 License
This project is licensed under the MIT License.
