# 🫀 Organ Allocation Engine

Matching organ donors to patients isn't just about checking blood types—it's a literal race against time and geography. 

I built this backend engine to handle that exact complexity. It’s an asynchronous API that matches available organs to waitlisted patients based on medical compatibility, urgency, and exact geographic distance, all while a background clock ticks down on the organ's viability.

##  What's Under the Hood?

* **Backend:** FastAPI, Python 3.11
* **Database:** PostgreSQL with PostGIS (for spatial math) + async SQLAlchemy
* **Authentication:** JWT (JSON Web Tokens) & bcrypt
* **Frontend UI:** Streamlit
* **DevOps:** Docker & Docker Compose

## The Coolest Engineering Bits

1. **Real-World Geography (PostGIS):** I didn't want to just mock distances. The database uses raw SQL and PostGIS `ST_DistanceSphere` to calculate the actual curvature-of-the-earth distance between hospitals in milliseconds.
2. **The Ticking Clock (Async Workers):** Organs expire. I built an independent `asyncio` background worker that constantly monitors the 'Cold Ischemia Time' of every available organ and automatically expires them if they take too long to match—without blocking the main API thread.
3. **Locked Down (JWT Auth):** You can't just let anyone add an organ to a database. The registration endpoints are completely secured with stateless JWT authentication.

##  Spin It Up in Seconds

I containerized the whole architecture so you don't have to mess with Python virtual environments or database installs. 

**1. Clone the repo**
`git clone https://github.com/hemanth2005-tech/organ-allocation-engine.git`
`cd organ-allocation-engine`

**2. Boot the containers**
`docker-compose up --build`

**3. See it live**
* **The Dashboard:** [http://localhost:8501](http://localhost:8501)
* **The API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

##  Test the Security

Want to test the matching engine? You'll need to log in first.
Go to the API Docs (Swagger UI), click the green **Authorize** padlock, and use this demo doctor account to get your JWT token:
* **Username:** `dr_smith`
* **Password:** `securepassword123`