# Resume RAG Assistant (Stage 05 project)

Resume-a kelvi kelkkalaam; badhil resume chunks-lerndhu mattum, citations-oda varum.

## Setup
```bash
uv sync
cp .env.example .env        # GEMINI_API_KEY vainga (.env-a GitHub-ku anuppaadheenga)
```
`data/resume.txt` vainga (phone, email, address nikkittu). Section heading thani line-la:
SUMMARY, SKILLS, EXPERIENCE, PROJECTS, EDUCATION, CERTIFICATIONS.

## Run
```bash
uv run resume-rag-ingest                          # chunks -> Chroma (oru thadava)
uv run pytest                                     # fake client; API call illa
uv run uvicorn resume_rag.api:app --reload        # http://127.0.0.1:8000/docs
```

## Try
```bash
curl -s localhost:8000/ask -H 'content-type: application/json' \
  -d '{"question":"What skills does the candidate have?"}'
```
Resume-la illadha kelvi-ku: `I do not know based on the resume.`

Build guide: Resume RAG Assistant Build Guide (Claude doc).
