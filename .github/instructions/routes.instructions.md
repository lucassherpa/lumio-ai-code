---
applyTo: "src/routes/**"
---
This is the HTTP layer and must stay thin:
- No SQL, no `sqlite3`, no database access. Delegate to `src/services`.
- No secrets or tokens.
- Only: parse input, call a service function, shape the JSON response.
