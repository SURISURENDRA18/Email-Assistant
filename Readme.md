Email Generation Assistant

Setup Instructions for mac m2
(1) Clone Repository:
git clone <your-repo-link>
cd email-assistant

(2)Create Virtual Environment:
python -m venv venv
source venv/bin/activate  

(3)Install Dependencies:
pip install -r requirements.txt

(4)Configure Environment Variables
Create .env file:
GROQ_API_KEY=
GROQ_MODEL=llama-3.3-70b-versatile


Running the Project
(1)Run Backend (FastAPI)
uvicorn app.main:app --reload

(2)Run UI (Streamlit)
cd ui
streamlit run app.py

Run Evaluation
python -m evaluation.run_all