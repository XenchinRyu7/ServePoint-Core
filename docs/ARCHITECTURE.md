Built In Monoltih Modular

servepoint-core/
├── app/
│   ├── api/                 # Pintu masuk HTTP (v1 routers)
│   ├── core/                # Konfigurasi global (DB connection, security, settings)
│   ├── models/              # SQLAlchemy database models (tabel database)
│   ├── schemas/             # Pydantic schemas (validasi request/response global)
│   ├── services/            # Logika bisnis inti & orkestrasi AI (Gemini SDK)
│   └── main.py              # FastAPI application factory & middleware
│
├── alembic/                 # Database migrations (Alembic + SQLAlchemy)
├── venv/                    # Python virtual environment lokal
├── .env.example             # Template environment variables
├── .gitignore               # Ignored files (.env, venv, __pycache__)
├── Dockerfile               # Production containerization setup
├── requirements.txt         # Daftar dependencies backend
└── README.md                # Dokumentasi arsitektur & cara instalasi