# AI Engineer Handbook - code

Runnable code for every lesson of the AI Engineer handbook. One folder per lesson, named by lesson number: `stage-05/5.2.4-metadata-filters/`.

Each lesson folder has: code, `README.md` (English, then simple Tamil), `output.txt` (real run output, or the reason it was not run), `requirements.txt`, `.env.example`.

- `manifest.json` lists every lesson: files, run command, status (`run` / `not-run` + reason / `written-new` / `missing`), and which lesson uses which file of the big projects.
- Shared helpers (`genai_common.py`, `rag_common.py`, ...) sit at the stage level, for example `stage-03/genai_common.py`. Run commands from the repo root.
- `projects/` has the two bigger lab projects.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # then put your own Gemini key in .env
python stage-03/3.1.3-tokens/count_tokens.py
```

## தமிழ்
ஒவ்வொரு lesson-க்கும் ஒரு folder. Repo root-ல இருந்து run command ஓட்டுங்க. `.env`-ல உங்க Gemini key போடுங்க; அதை GitHub-ல push பண்ணாதீங்க. `manifest.json`-ல எந்த lesson ஓடிச்சு, எது ஓடல, ஏன்னு இருக்கு.
