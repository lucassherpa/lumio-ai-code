# Lumio code standards

This service uses a strict layered architecture. Follow it in every suggestion.

- `src/routes/`      HTTP layer ONLY. Parse the request, call a service, return a
                     response. NO SQL, NO database calls, NO business logic, NO secrets.
- `src/services/`    Orchestration only. Coordinates dal + integrations. No SQL.
- `src/dal/`         Data access. SQL queries + models live here, parameterized.
- `src/integrations/` External API business logic.
- `src/connectors/`  Database connector wrapper.

Hard rules:
- Never put SQL or `sqlite3` / database calls in `src/routes/`.
- Never hardcode secrets, tokens, or passwords. Use environment variables.
- Always use parameterized queries. Never build SQL with f-strings.
- KISS. Fail fast. Small functions.
