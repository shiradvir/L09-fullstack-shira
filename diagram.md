```mermaid
sequenceDiagram
  participant Phone as טלפון / דפדפן
  participant Pages as חדר אוכל (Pages)
  participant Worker as מטבח (Worker)
  Phone->>Pages: פתיחת האתר ולחיצה על כפתור
  Pages->>Worker: fetch(?dish=N)
  Worker-->>Pages: JSON + CORS
  Pages-->>Phone: הצגת התשובה
```
