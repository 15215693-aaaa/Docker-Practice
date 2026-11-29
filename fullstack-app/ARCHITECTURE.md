# C4 Container Diagram

```mermaid
flowchart TD
    U[Користувач] -->|HTTP 8081| F["Frontend - HTML / Nginx :80"]
    F -->|HTTP| B["Backend - Python Flask :5000"]
    B -->|SQL / TCP| D["Database - PostgreSQL :5432"]
    B -->|TCP| R["Cache - Redis :6379"]
```
