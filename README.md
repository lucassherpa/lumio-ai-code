# Lumio AI Code

Product service with a strict layered architecture:

```
src/routes/        HTTP only (thin: parse -> call service -> respond)
src/services/      orchestration only
src/dal/           data access (SQL + models, parameterized)
src/integrations/  external API logic
src/connectors/    DB connector wrapper
main.py            entry point
```

The standard is declared for AI assistants in `.github/copilot-instructions.md`
and enforced at the pull request by `arch-check` (required) + CodeQL.
