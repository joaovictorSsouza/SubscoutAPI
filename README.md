SubscoutAPI 🚀
A production-ready REST API for SaaS subscription management, built with FastAPI and PostgreSQL. Designed to handle the full subscription lifecycle — from user authentication to automatic expiration tracking and real-time currency conversion.

💼 Portfolio project focused on clean architecture, real-world patterns, and modern Python backend development.

✨ Features

🔐 JWT Authentication — Secure signup, login, and protected routes via OAuth2PasswordBearer
📦 Subscription Management — Create, update, cancel, and list subscriptions per user
💱 Currency Conversion — Real-time BRL/USD/EUR conversion via AwesomeAPI with in-memory caching and fallback
⏰ Background Tasks — Automatic expiration of overdue subscriptions on every request cycle
📊 Dashboard Endpoint — Aggregated subscription summary with total cost in multiple currencies
🗃️ Database Migrations — Full Alembic integration with versioned migration history
🛡️ Password Security — Bcrypt hashing via Passlib

🛠️ Tech Stack
LayerTechnologyFrameworkFastAPIORMSQLModelDatabasePostgreSQLMigrationsAlembicAuthpython-jose + passlib (bcrypt)External APIAwesomeAPI (currency)RuntimePython 3.11+

📁 Project Structure
SubscoutAPI/
├── app/
│ ├── main.py # FastAPI app entrypoint
│ ├── database.py # Engine and session setup
│ ├── models/
│ │ ├── user.py # User model
│ │ └── subscription.py # Subscription model
│ ├── routers/
│ │ ├── auth.py # /auth endpoints (signup, login)
│ │ ├── subscriptions.py # /subscriptions CRUD
│ │ └── dashboard.py # /dashboard summary
│ ├── schemas/ # Pydantic request/response schemas
│ ├── services/
│ │ ├── auth_service.py # JWT creation and validation
│ │ ├── currency_service.py # AwesomeAPI integration + cache
│ │ └── subscription_service.py
│ └── dependencies.py # get_current_user via JWT
├── migrations/ # Alembic migration versions
├── alembic.ini
├── .env.example
├── requirements.txt
└── README.md

⚙️ Getting Started
Prerequisites

Python 3.11+
PostgreSQL running locally or via Docker

1. Clone the repository
   bashgit clone https://github.com/joaovictorSsouza/SubscoutAPI.git
   cd SubscoutAPI
2. Create and activate a virtual environment
   bashpython -m venv venv
   source venv/bin/activate # Linux/macOS
   venv\Scripts\activate # Windows
3. Install dependencies
   bashpip install -r requirements.txt
4. Configure environment variables
   bashcp .env.example .env
   Edit .env with your values:
   envDATABASE_URL=postgresql://user:password@localhost/subscoutapi
   SECRET_KEY=your-super-secret-key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
5. Run database migrations
   bashalembic upgrade head
6. Start the server
   bashuvicorn app.main:app --reload
   API available at: http://localhost:8000
   Interactive docs: http://localhost:8000/docs

🔌 API Endpoints
Auth
MethodEndpointDescriptionPOST/auth/signupRegister a new userPOST/auth/loginAuthenticate and receive JWT token
Subscriptions
MethodEndpointDescriptionGET/subscriptionsList all subscriptions for current userPOST/subscriptionsCreate a new subscriptionPUT/subscriptions/{id}Update a subscriptionDELETE/subscriptions/{id}Cancel a subscription
Dashboard
MethodEndpointDescriptionGET/dashboardSummary with totals and currency conversion

🔒 All /subscriptions and /dashboard routes require a valid Bearer token.

🔐 Authentication Flow
POST /auth/login
→ Returns: { access_token, token_type }

Authorization: Bearer <token>
→ Decoded via python-jose → Identifies current user

💱 Currency Conversion
The /dashboard endpoint returns subscription totals in BRL, USD, and EUR using live exchange rates from AwesomeAPI. Rates are cached in memory to avoid excessive external calls, with a static fallback in case the API is unavailable.

🔄 Background Tasks
On every relevant request, a background task runs to check for subscriptions past their renewal date and automatically marks them as expired. This simulates a lightweight scheduler without requiring Celery or external cron jobs.

🌱 Environment Variables
VariableDescriptionDATABASE_URLPostgreSQL connection stringSECRET_KEYSecret for JWT signingALGORITHMJWT algorithm (default: HS256)ACCESS_TOKEN_EXPIRE_MINUTESToken expiration time in minutes

📌 Roadmap

Remove user_id from route params — use JWT identity instead
Refresh token support
Pagination for subscription listing
Docker + docker-compose setup
Unit and integration tests

👨‍💻 Author
João Victor
