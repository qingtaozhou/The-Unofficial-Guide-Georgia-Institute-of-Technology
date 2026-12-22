"""Record three uncached generation passes and one local out-of-scope gate pass."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import time

from questions import QUESTIONS, OUT_OF_SCOPE

ROOT = Path(__file__).resolve().parent


def fingerprint(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def render_report(data):
    """Render captured output without treating phrase matches as correctness."""
    lines = [f"# Evaluation: {data['label']}", "", f"Started: {data['started_at']}",
             "", "Producer: `run_eval.py:run_evaluation()`; generation: `query.py:ask()`.",
             "No response cache is used. Each generation attempt calls ask separately.",
             "Expected-phrase checks are diagnostic only; retrieval correctness requires review.", "",
             "## Criterion run log", "",
             "| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |",
             "|---|---|---|---|---|---|"]
    lines += [
        "| 1. Retrieved chunks contain the answer | 4/5 | REVIEW | REVIEW | REVIEW | PENDING |",
        "| 2. Every answer names a source document | Every answer | REVIEW | REVIEW | REVIEW | PENDING |",
        "| 3. Out-of-scope gate refusal | 4/5 | See gate evidence | Same measurement | Same measurement | PENDING |",
        "| 4. Student chunk criterion | Awaiting author | — | — | — | UNDEFINED |",
        "| 5. Student chosen criterion | Awaiting author | — | — | — | UNDEFINED |",
        "", "Do not assign MET/MISSED until the captured evidence has been judged against",
        "the frozen criteria. Undefined criteria are not passes or measured misses.", "",
        "## Actual question outputs", ""]
    for row in data['questions']:
        lines += [f"### Run {row['run']}, question {row['number']}", "", row['question'], "",
                  f"Elapsed seconds: {row['elapsed_seconds']:.3f}; best distance: {row.get('best_distance')}; "
                  f"gate allowed: {row.get('gate_allowed')}; expected phrase matched: {row.get('expects_match')}", "",
                  "```text", row.get('answer', '') or row.get('error', ''), "```", "",
                  "Sources:", "```text", '\n'.join(row.get('sources', [])), "```", "",
                  "Retrieved chunks (actual output for criterion 1 and diagnosis):", "```json",
                  json.dumps(row.get('retrieved_chunks', []), ensure_ascii=False, indent=2), "```", ""]
    lines += ["## Out-of-scope gate evidence", "",
              "Measured once through retrieve() and has_relevant_context(); no generation calls.",
              "A gate miss is recorded without forwarding that question to the model.", "",
              "```json", json.dumps(data['out_of_scope'], ensure_ascii=False, indent=2), "```", "",
              "## Chunk evidence", "", "Computed from stored chunks.json by run_evaluation().", "",
              "```json", json.dumps(data['chunk_stats'], indent=2), "```", ""]
    return '\n'.join(lines)


def run_evaluation(label):
    """Write evidence after every attempt, preserving failures and partial runs."""
    import query
    from embed_retrieve import retrieve

    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    folder = ROOT / 'results'
    folder.mkdir(exist_ok=True)
    base = folder / f'{label}-{stamp}'
    files = ['query.py', 'embed_retrieve.py', 'chunk.py', 'questions.py',
             'criteria.md', 'chunks.json', 'run_eval.py']
    data = dict(label=label, started_at=stamp, complete=False,
                model=query.MODEL_NAME, gate_threshold=query.RELEVANCE_DISTANCE_THRESHOLD,
                response_cache=False, successful_generation_calls=0,
                fingerprints={name: fingerprint(name) for name in files},
                criteria_snapshot=(ROOT / 'criteria.md').read_text(),
                questions=[], out_of_scope=[], chunk_stats={})

    def save():
        base.with_suffix('.json').write_text(json.dumps(data, ensure_ascii=False, indent=2))
        base.with_suffix('.md').write_text(render_report(data))

    save()
    for run in range(1, 4):
        for number, item in enumerate(QUESTIONS, 1):
            row = dict(run=run, number=number, **item)
            start = time.perf_counter()
            try:
                # ask performs retrieval anew; its cached embedding model is not an answer cache.
                result = query.ask(item['question'])
                row.update(result)
                row['best_distance'] = min((c['distance'] for c in result['retrieved_chunks']), default=None)
                row['gate_allowed'] = query.has_relevant_context(result['retrieved_chunks'])
                data['successful_generation_calls'] += int(row['gate_allowed'])
                row['expects_match'] = item['expects'].casefold() in result['answer'].casefold()
            except Exception as exc:
                # Avoid serializing exception messages that might include credentials.
                row['error'] = f'{type(exc).__name__}: evaluation attempt failed; no answer recorded.'
                try:
                    chunks = retrieve(item['question'])
                    row['retrieved_chunks'] = chunks
                    row['retrieval_repeated_after_error'] = True
                    row['best_distance'] = min((c['distance'] for c in chunks), default=None)
                    row['gate_allowed'] = query.has_relevant_context(chunks)
                except Exception as retrieval_exc:
                    row['retrieval_error_type'] = type(retrieval_exc).__name__
            row['elapsed_seconds'] = time.perf_counter() - start
            data['questions'].append(row)
            save()
            print(f'Run {run} question {number}: {"ERROR" if "error" in row else "recorded"}', flush=True)
    for question in OUT_OF_SCOPE:
        chunks = retrieve(question)
        allowed = query.has_relevant_context(chunks)
        data['out_of_scope'].append(dict(question=question, gate_allowed=allowed,
            best_distance=min((c['distance'] for c in chunks), default=None),
            answer=None if allowed else query.INSUFFICIENT_ANSWER,
            generation_called=False, retrieved_chunks=chunks))
        save()
    chunks = json.loads((ROOT / 'chunks.json').read_text())
    lengths = [len(c['text']) for c in chunks]
    data['chunk_stats'] = dict(count=len(lengths), minimum=min(lengths), maximum=max(lengths),
                              average=sum(lengths)/len(lengths),
                              lengths_by_id={c['chunk_id']: len(c['text']) for c in chunks})
    data['files_unchanged_during_run'] = all(fingerprint(name) == digest for name, digest in data['fingerprints'].items())
    data['complete'] = True
    save()
    print(f'Evidence: {base.with_suffix(".md")}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--label', required=True, help='For example: before or after')
    args = parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_-]+', args.label):
        parser.error('label must use letters, digits, underscores or hyphens')
    # Resolve local .env and vector-store paths consistently.
    import os
    os.chdir(ROOT)
    run_evaluation(args.label)


if __name__ == '__main__':
    main()
