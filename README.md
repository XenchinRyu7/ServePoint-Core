# ServePoint Core AI Engine

ServePoint Core is a high-performance, modular backend engine built with **FastAPI (Python 3.10+)**. It serves as the central orchestration hub for the ServePoint B2B SaaS restaurant assistant, bridging client interfaces (tablet kiosks) with advanced AI models and ordering systems.

---

## 🏗️ Architecture Overview

The system is designed following a clean, maintainable, and production-ready backend structure, separating concerns across global configurations, domain modules, and database layers.

```text
servepoint-core/
├── app/
│   ├── api/                 # HTTP Entrypoints & Routers (v1)
│   ├── core/                # Global configs, database, security
│   ├── models/              # SQLAlchemy Database Models
│   ├── schemas/             # Pydantic Validation Schemas
│   ├── services/            # Business Logic & AI Orchestration (Google GenAI)
│   └── main.py              # FastAPI Application Factory & Middleware
├── alembic/                 # Database Migrations
├── venv/                    # Python Virtual Environment
├── .env.example             # Environment Variables Template
├── Dockerfile               # Production Containerization Setup
├── requirements.txt         # Pinned Python Dependencies
└── README.md                # Project Documentation