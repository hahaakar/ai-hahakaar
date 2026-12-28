# HAHAAKAR Spring API
Java 21 / Spring Boot API and a same-origin researcher dashboard.

## Local run
Requires Java 21 and Maven. The default database is a local file-backed H2 database.
```bash
cd backend/spring-api
mvn spring-boot:run
```
Open http://localhost:8080/.

## API
- GET /api/v1/health
- GET /api/v1/categories
- GET /api/v1/leaderboard — intentionally empty until verified results are published.
- GET /api/v1/experiments — latest 100 metadata records.
- POST /api/v1/experiments — requires X-Research-Token.

Set HAAKAAKAR_RESEARCH_TOKEN (exact variable: HAHAAKAR_RESEARCH_TOKEN) before enabling experiment creation. If unset, POST returns 503. Use a long random value from a secret manager; do not put it in source control or browser storage. The dashboard asks for it per submission.

## PostgreSQL / Cloud Run
Set SPRING_DATASOURCE_URL, SPRING_DATASOURCE_USERNAME, SPRING_DATASOURCE_PASSWORD, and HAHAAKAR_RESEARCH_TOKEN. Use Cloud SQL connectivity and Secret Manager references. Provision a managed PostgreSQL database before deployment. This repository does not create cloud resources or deploy automatically.

## Scope
This milestone stores experiment metadata only. It does not store raw prompts/responses, provider credentials, reviewer identities, or scores. It does not execute provider calls. Add stronger identity-based access control, audit events, retention rules, and encrypted result storage before accepting sensitive research data or enabling public write access.
