# 🫀 Organ Allocation Engine

An asynchronous, high-concurrency spatial matching engine that connects organ donors with critically ill patients in real-time. 

##  The Architecture
This system moves beyond basic CRUD operations by implementing real-time geographic spatial math and asynchronous background workers.

* **Backend:** Python, FastAPI, SQLAlchemy, Alembic
* **Database:** Serverless PostgreSQL on Neon.tech
* **Spatial Engine:** PostGIS (Calculates exact spherical distance in kilometers between hospitals)
* **Frontend:** Streamlit Command Center
* **Concurrency:** Asyncio background workers for tracking Cold Ischemia Time

## Core Features
1. **The Matching Algorithm:** Cross-references donor and patient blood types, calculates overlapping HLA markers, and runs raw PostGIS queries to sort recipients by geographic proximity and urgency.
2. **The Ticking Clock:** An independent background worker runs continuously to track "Cold Ischemia Time", automatically expiring organs that pass the 5-minute viability threshold.
3. **Live Command Center:** A Streamlit dashboard that interfaces with the FastAPI endpoints to trigger the matching algorithm visually.

##  How to Run Locally
1. Clone the repository and create a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the Backend API: `uvicorn app.main:app --reload`
4. Start the Frontend Dashboard: `streamlit run frontend.py`