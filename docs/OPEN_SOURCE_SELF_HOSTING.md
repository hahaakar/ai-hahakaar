# Open-source and self-hosted stack

## Runtime baseline
| Layer | Version / choice | Notes |
|---|---|---|
| Java | Eclipse Temurin 25 | LTS OpenJDK distribution |
| Spring Boot | 4.2.1 | Spring MVC, Data JPA, Actuator |
| Maven | 3.10.3 | Build container and local build |
| Python | 3.14 | Conservative stable target for evaluator dependency compatibility |
| PostgreSQL | 18 | Self-hosted persistence service |
| Ollama | 0.40.26 | Local inference runtime; model license varies by model |
| Container runtime | Docker Engine or Podman | Compose-compatible |
| CI | GitHub Actions | Workflow is open; hosted runner service is not self-hosted |

## Start local infrastructure

Set a strong local-only password before starting services:

```bash
export POSTGRES_PASSWORD='replace-with-a-local-secret'
docker compose -f infrastructure/compose.yaml up -d
```

The Compose file binds ports to loopback only. Do not expose PostgreSQL or Ollama directly to the public internet. Ollama does not download model weights automatically:

```bash
ollama pull qwen3:8b
```

Review the model card and license before using or redistributing any weights. “Open weights” does not automatically mean OSI-approved open source.

## API database configuration

The API still defaults to file-backed H2 to preserve the existing zero-configuration developer workflow. To use PostgreSQL, configure:

```bash
SPRING_DATASOURCE_URL=jdbc:postgresql://localhost:5432/hahakaar
SPRING_DATASOURCE_USERNAME=hahakaar
SPRING_DATASOURCE_PASSWORD='<same local password>'
```

A Flyway migration and schema baseline are intentionally not claimed in this increment; the current JPA entity schema is not yet migrated. Keep Hibernate schema update limited to local development. Before production self-hosting, add reviewed Flyway migrations and set `spring.jpa.hibernate.ddl-auto=validate`.

## What remains before production
- Add Flyway migrations and PostgreSQL/Testcontainers integration tests.
- Replace the static dashboard with a version-pinned React + TypeScript application.
- Add the Ollama adapter to the evaluator and test it without requiring a model download in CI.
- Add deployment hardening: reverse proxy/TLS, authentication, backups, restore drills, monitoring and secret rotation.
- Consider Forgejo plus a self-hosted runner if the entire source-control and CI control plane must also be self-hosted.
