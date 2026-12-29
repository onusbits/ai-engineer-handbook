"""Stage 06 shared helpers: Gemini client, run_agent() tool loop, ask(), embed(), run_cli().

Every stage06 lesson imports this, so the repeated code is written only once.
"""
import json
import sys

from dotenv import load_dotenv         # .env-la irukka API key load
from google import genai
from google.genai import types

LLM = "gemini-3.8-flash"               # stage 04-la use pannina adhe model
EMBED_MODEL = "gemini-embedding-2"     # stage 05-la use pannina adhe model
EMBED_SIZE = 768
MAX_ROUNDS = 5                         # agent endless-a ottaama irukka limit

load_dotenv()
# attempts=1: 429 (quota) vandhaa silent-aa retry panni hang aagaama udane error kaattum
client = genai.Client(
    http_options=types.HttpOptions(retry_options=types.HttpRetryOptions(attempts=1))
)


def ask(prompt):
    # Tool illaama simple prompt -> text answer
    return client.interactions.create(model=LLM, input=prompt).output_text.strip()


def embed(texts, kind="document"):
    # Stage 05 maadhiri: query, document-ku prefix vera vera
    prefix = "task: search result | query: " if kind == "query" else "title: none | text: "
    result = client.models.embed_content(
        model=EMBED_MODEL,
        contents=[types.Content(parts=[types.Part(text=prefix + t)]) for t in texts],
        config=types.EmbedContentConfig(output_dimensionality=EMBED_SIZE),
    )
    return [e.values for e in result.embeddings]


def call_tool(functions, name, args):
    # Tool-a code-lae nadathum. Error vandhaalum crash aagaama model-ku sollum.
    if name not in functions:
        return {"error": f"unknown tool: {name}"}
    try:
        return functions[name](**args)
    except Exception as exc:           # tool fail aanaa model adhai paathu recover pannum
        return {"error": str(exc)}


def run_agent(question, declarations, functions, max_rounds=MAX_ROUNDS):
    # step 1: question + tool declarations model-ku anuppu
    interaction = client.interactions.create(model=LLM, input=question, tools=declarations)

    for round_no in range(1, max_rounds + 1):
        # step 2: model tool vendumnu kettaa function_call steps irukkum
        calls = [s for s in interaction.steps if s.type == "function_call"]
        if not calls:
            return interaction.output_text.strip()   # tool illa -> final answer

        # step 3: ovvoru call-um code-lae nadathi result edu
        results = []
        for call in calls:
            args = dict(call.arguments or {})
            output = call_tool(functions, call.name, args)
            print(f"Round {round_no}: {call.name}({args}) -> {output}")
            results.append({
                "type": "function_result",
                "name": call.name,
                "call_id": call.id,                  # call id match aaganum
                "result": [{"type": "text", "text": json.dumps(output)}],
            })

        # step 4: results-a model-ku thirumba anuppu; adhu answer ezhudhum
        interaction = client.interactions.create(
            model=LLM,
            previous_interaction_id=interaction.id,
            tools=declarations,
            input=results,
        )

    return "Step limit reached."


def run_cli(default_question, declarations, functions):
    # Run file-la 3 line-la agent start panna: question argument illana default question
    question = sys.argv[1] if len(sys.argv) > 1 else default_question
    print(f"Question: {question}")
    print("Answer:", run_agent(question, declarations, functions))
