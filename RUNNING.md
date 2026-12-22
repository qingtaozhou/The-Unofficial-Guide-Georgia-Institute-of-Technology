# Running the Unofficial GT Course Guide

Use Python with the packages in `requirements.txt`. On the current machine:

```bash
/opt/anaconda3/bin/python app.py
```

The interface defaults to Gradio's available port range. To choose port 9000:

```bash
GRADIO_SERVER_PORT=9000 /opt/anaconda3/bin/python app.py
```

Open the localhost URL printed by Gradio. Keep the terminal process running.

## Credentials and generation

Put your Groq API key in `.env` in the repository root:

```dotenv
GROQ_API_KEY=your_actual_key
```

This file is ignored by Git. Never commit or share the actual key.
`query.py` currently uses `openai/gpt-oss-120b`; the former
`llama-3.3-70b-versatile` returned `model_not_found` for this account.
The server must restart after changes to Python code. The key is loaded when
answer generation runs; restart after replacing a key already loaded into a
running process.

Generation sends the question and retrieved document text to Groq. Local
chunking and chunk verification do not send documents to Groq.

## Rebuild after editing documents or chunking

Run these commands in order using the same Python environment:

```bash
python3 ingest.py
python3 chunk.py --output chunks.json
python3 verify_chunks.py
python3 embed_retrieve.py --build
```

The embedding stage may download its model if it is not already cached.

## Ask a question from the terminal

```bash
python3 query.py --question "Is CS 7641 worth taking for industry ML?"
```

Read both the answer and its source list. A fresh run is needed to verify
end-to-end generation with the replacement model.

## Assignment artifacts

- `questions.py`: five existing evaluation questions and `expects` phrases.
- `criteria.md`: supplied criteria and required student-authored fields.
- README: corpus choice, design decisions, five sample chunks, earlier results.

This repository does not implement the separate starter's corpus selector,
`app.py index`, `app.py chunks`, or `advice_threads` corpus. Its CLI commands
are the ones documented above.

## Three-pass evaluation

After completing `criteria.md`, run:

```bash
/opt/anaconda3/bin/python run_eval.py --label before
```

This sends up to 15 question-and-excerpt payloads to Groq. It writes timestamped
`results/before-*.json` and `.md` files, including partial progress if interrupted.
No generation response cache is used. Out-of-scope gate checks stay local.
Review the evidence and fill the five-criterion table before diagnosing and making
one improvement. Then rerun with `--label after`. Do not change criteria or questions
between comparison runs. Keep real result files as evidence; mock verification
outputs are not evaluation evidence.
