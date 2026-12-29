"""Question, chunk ids, scores mattum log. Resume text-a log pannaadhu."""
import logging

from resume_rag import config

logging.basicConfig(
    filename=config.ROOT / "app.log",
    level=logging.INFO,
    format="%(asctime)s %(message)s",
)
log = logging.getLogger("resume_rag")


def log_query(question, chunks, grounded):
    scores = ", ".join(f"{c['id']}={c['score']:.2f}" for c in chunks) or "none"
    log.info("q=%r chunks=[%s] grounded=%s", question, scores, grounded)
