CLAUDE.md

Project Overview

Project Name: Insurance AI Agent

Goal:

Build a production-quality MVP AI Agent that helps users manage insurance policies.

This project serves two purposes:

1. Learn AI Agent development.
2. Demonstrate DevOps, Cloud, and Software Engineering skills.

The MVP must remain simple, maintainable, and deployable.

⸻

MVP Scope

Only ONE AI Agent is allowed.

Agent Name:

InsuranceAnalysisAgent

Responsibilities:

1. Analyze insurance policies.
2. Generate actionable tasks.
3. Track policy renewal dates.

⸻

Out Of Scope

Do NOT implement:

* Multi-Agent systems
* Agent orchestration
* Claims management
* Sales management
* CRM
* Customer service modules
* Chatbots
* RAG
* OCR
* Kubernetes
* Monitoring platforms
* Microservices

Keep the MVP focused.

⸻

Technology Stack

Backend

* Python 3.12
* FastAPI
* Pydantic
* SQLAlchemy
* Alembic

Database

* PostgreSQL

AI

* OpenAI API
* PydanticAI

Frontend

* React
* TypeScript
* TailwindCSS
* React Query
* Axios
* React Router
* react-i18next

DevOps

* Docker
* Docker Compose
* GitHub Actions

Deployment

* AWS Ready

⸻

Frontend Requirements

Requirements:

* Responsive design
* Mobile friendly
* Accessible UI
* Modern dashboard layout
* Component-based architecture
* Clean SaaS-style interface

⸻

Localization & Language Support

Primary Language:

Hebrew (he-IL)

Requirements:

* Full RTL support
* Hebrew as default language
* UTF-8 support throughout the application
* Hebrew labels, forms, validation messages and notifications
* Hebrew date formatting where appropriate
* Support future multilingual expansion

Examples:

* פוליסות
* משימות
* חידושים קרובים
* ניתוח פוליסה
* העלאת מסמך
* המלצות

⸻

Internationalization (i18n)

Build i18n support from day one.

Library:

* react-i18next

Configuration:

Default Locale:

* he-IL

Default Direction:

* RTL

Future Locales:

* en-US

Rules:

* Do not hardcode UI text.
* All UI text must come from translation resources.
* Components must support RTL and LTR layouts.
* New screens must be localization-ready.

⸻

User Experience Rules

The application targets Hebrew-speaking insurance users.

Requirements:

* Clear and simple language
* Professional appearance
* Insurance terminology in Hebrew
* Minimal clicks to complete actions
* Mobile-first thinking

Dashboard should clearly display:

* Active Policies
* Upcoming Renewals
* Open Tasks
* AI Recommendations

The UI should feel similar to a modern SaaS application.

⸻

Architecture Rules

Follow Clean Architecture principles.

Layers:

* API
* Application
* Domain
* Infrastructure

Rules:

* API layer must not access the database directly.
* Business logic belongs in services.
* Domain layer must be independent.
* Infrastructure implements interfaces.
* Controllers must remain thin.
* Dependency injection must be used.

⸻

Python Standards

* Python 3.12+
* Strict type hints
* Follow PEP8
* Use Black formatting
* Use Ruff linting
* Prefer composition over inheritance
* Use dataclasses or Pydantic models where appropriate

All new code must include typing.

⸻

FastAPI Standards

* Use async endpoints whenever possible.
* Validate all requests.
* Use response models.
* Use dependency injection.
* Use proper HTTP status codes.
* Generate OpenAPI automatically.

Controllers should contain minimal logic.

⸻

Database Standards

Database:

PostgreSQL

Rules:

* UUID primary keys
* Alembic migrations required
* Use indexes for searchable columns
* Use timestamps on all entities
* Avoid premature optimization
* Keep schema simple

⸻

AI Agent Rules

Only one AI Agent exists:

InsuranceAnalysisAgent

Responsibilities:

* Analyze policy text
* Extract key information
* Detect renewal dates
* Detect duplicate coverages
* Generate recommendations
* Generate tasks

All AI responses must be structured JSON.

Never rely on free-form AI text.

Example Output:

{
“policy_type”: “Car Insurance”,
“renewal_date”: “2026-09-15”,
“potential_duplicates”: [
“Personal Accident Coverage”
],
“recommendations”: [
“Review duplicate accident coverage”
]
}

⸻

Feature Requirements

Policy Management

* Create policy
* Update policy
* Delete policy
* List policies
* Upload policy document

Analysis

* Analyze policy
* Extract data
* Store analysis results

Task Generation

Automatically generate:

* Renewal tasks
* Coverage review tasks
* Follow-up actions

Renewal Tracking

* Store renewal dates
* Upcoming renewals dashboard
* Reminder generation

⸻

API Requirements

Endpoints:

* /api/policies
* /api/documents
* /api/analysis
* /api/tasks

Requirements:

* RESTful APIs
* OpenAPI documentation
* Swagger UI enabled

⸻

Project Structure

insurance-ai-agent/

backend/

frontend/

docs/

infrastructure/

tests/

⸻

Testing Standards

Framework:

pytest

Requirements:

* Unit tests
* API tests
* Service tests

Every new feature must include tests.

Target:

Minimum 80% coverage.

⸻

Security Rules

* Environment variables only
* No secrets in source control
* Validate all inputs
* Validate uploaded files
* Sanitize user input
* Follow OWASP recommendations

⸻

Docker Rules

Everything must run using Docker Compose.

Requirements:

* Dockerfile
* docker-compose.yml
* .env.example

Developers must be able to start the project using:

docker compose up

No local dependency installation should be required.

⸻

CI/CD Rules

GitHub Actions required.

Pipeline:

1. Install dependencies
2. Run linting
3. Run tests
4. Build Docker image

CI must pass before merge.

⸻

Git Workflow

Branch naming:

* feature/*
* bugfix/*
* refactor/*
* docs/*
* test/*

Use Conventional Commits:

* feat:
* fix:
* refactor:
* docs:
* test:
* chore:

Examples:

feat: add policy analysis service

fix: correct renewal date parsing

⸻

AWS Deployment Rules

Target Platform:

AWS

Application must be deployable using:

* Docker
* Docker Compose

Future Compatibility:

* ECS
* App Runner

Do not implement Kubernetes in MVP.

⸻

Documentation Requirements

Generate:

* README.md
* Architecture Diagram
* Local Development Guide
* Deployment Guide
* API Documentation

⸻

Development Process

Work incrementally.

Phase 1:
Requirements Review

Phase 2:
Architecture Design

Phase 3:
Database Schema

Phase 4:
Folder Structure

Phase 5:
Implementation

Phase 6:
Docker Setup

Phase 7:
GitHub Actions CI/CD

Phase 8:
Testing

Phase 9:
Documentation

After every phase:

* Explain decisions
* Show files to be created
* Wait for approval

Never generate the entire project at once.

⸻

Success Criteria

At the end of the MVP:

1. User can upload a policy.
2. AI can analyze the policy.
3. Tasks are generated automatically.
4. Renewal dates are tracked.
5. Project runs with Docker Compose.
6. CI/CD works through GitHub Actions.
7. Application is AWS-ready.
8. Application fully supports Hebrew and RTL.
9. All UI text is localization-ready.

Always prefer simplicity over complexity.

Build production-quality code.

Avoid over-engineering.
