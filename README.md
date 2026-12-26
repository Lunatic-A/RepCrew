# Rep Crew
A mobile fitness habit app for beginners, with fixed quick workouts and an AI workout planner.

Files: `index.html` (the app), `main.py` (FastAPI server and Groq call), `requirements.txt`.

Run locally: `pip install -r requirements.txt`, put `GROQ_API_KEY=your_key` in `.env`, then `uvicorn main:app` and open http://127.0.0.1:8000.

Deploy: import the repository in Vercel and add `GROQ_API_KEY` as an environment variable.

How it works: `S` holds your data (saved in localStorage), `view()` builds the screen, the click handler updates it, and the form sends your choices to `/api/workout-plan`.

Limits: crew members are sample data, cheers and invites do not sync, and reps are self-reported. AI plans are general suggestions, not medical advice.

Credit: Manrope font (Google Fonts), Groq (openai/gpt-oss-20b).
