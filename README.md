# The Unofficial Guide — Georgia Institute of Technology

## Domain

This system covers Georgia Tech graduate CS/ML course reviews and course-selection guidance. It focuses on practical student-facing questions that official course descriptions do not answer well: workload, exam style, professor differences, course sequencing, career relevance, and what to do when a course goes badly.

This knowledge is valuable because Master's students often make expensive semester-planning decisions with incomplete information. The useful advice is scattered across Rate My Professors, Reddit, Discord-style discussions, Piazza posts, student blogs, survey summaries, and career forums. The goal of this project is to retrieve and synthesize those informal perspectives while keeping answers tied to visible source chunks.

## Document Sources

| # | Source | Type | URL or file path |
|---|--------|------|-----------------|
| 1 | Prof. Isbell CS 7641 review | Rate My Professors-style review | `documents/01_ratemyprofs_CS7641_Isbell.txt` |
| 2 | Prof. Bhatia CS 7646 review | Rate My Professors-style review | `documents/02_ratemyprofs_CS7646_Bhatia.txt` |
| 3 | Prof. Doroudi CS 6340 review | Rate My Professors-style review | `documents/03_ratemyprofs_CS6340_Doroudi.txt` |
| 4 | Grad ML course comparison thread | Reddit-style discussion | `documents/04_reddit_gatechcs_gradcoursecomparison.txt` |
| 5 | CS 6505 recovery thread | Reddit-style discussion | `documents/05_reddit_gatech_CS6505_struggling.txt` |
| 6 | Master's course-planning guide | Student blog | `documents/06_blog_MastersProgram_CoursePlanning.txt` |
| 7 | CS 7641 vs CS 6340 discussion | Discord-style transcript | `documents/07_discord_CS_7641_Discussion.txt` |
| 8 | CS 7641 exam tips | Reddit-style discussion | `documents/08_reddit_CS7641_ExamTips.txt` |
| 9 | CS 7641 study guidance | Piazza-style instructor post | `documents/09_piazza_CS7641_StudyGuidance.txt` |
| 10 | Master's course-selection survey | Survey compilation | `documents/10_survey_MS_CourseSelectionGuide.txt` |
| 11 | CS 7641 vs CS 6340 comparison | Student blog | `documents/11_blog_7641_vs_6340.txt` |
| 12 | MS career reality discussion | Blind-style career forum post | `documents/12_blind_MS_CareerReality.txt` |

## Chunking Strategy

**Chunk size:** 600 characters.

**Overlap:** 100 characters.

**Why these choices fit your documents:** The corpus is made of short professor reviews plus medium-length discussions, surveys, and blog posts. My first version used 300-character chunks with 50 characters of overlap, but testing showed that advice sequences were sometimes split too aggressively. For example, the CS 6505 recovery thread separated the student's problem, the instructor's recommendations, and peer recovery advice into fragments. Increasing to 600 characters with 100 characters of overlap kept the question and useful advice together while still keeping chunks small enough for targeted retrieval.

The chunker also tries to preserve tier/ranking sections and numbered-list blocks, because many source documents use ranked course lists or step-by-step recovery advice. Documents are cleaned during ingestion and each chunk keeps metadata including source filename, chunk id, character positions, course codes, professor, source type, and date.

**Final chunk count:** 65 chunks across 12 documents.

## Milestone 1: Run the Existing Pipeline

This project uses its own Georgia Tech course-advice corpus: 12 local documents
in `documents/`, including short professor reviews and longer discussions,
planning guides, and study advice. Read documents 01, 05, 06, and 09 to compare
review-style facts with advice spread across paragraphs and numbered lists.
These sources are informal perspectives, not verified official course policy.

Unlike the assignment starter, this repository does not contain `corpora/`,
`config.py`, or an `app.py index` command. Use this project's actual commands:

```bash
python3 -m pip install -r requirements.txt
# Add GROQ_API_KEY to .env locally, then:
python3 ingest.py
python3 chunk.py --output chunks.json
python3 verify_chunks.py
python3 embed_retrieve.py --build
python3 query.py --question "Is CS 7641 worth taking for industry ML?"
python3 app.py
```

Use a Python environment with the dependencies installed. On this machine,
`/opt/anaconda3/bin/python` is that interpreter. See [RUNNING.md](RUNNING.md)
for port configuration, model configuration, and the distinction between local
checks and generation requests that send retrieved text to Groq.

**Verification record:** A generic request to `openai/gpt-oss-120b` succeeded
during setup. The existing Evaluation Report records earlier end-to-end results;
a fresh end-to-end run with the replacement model has not been verified here.
Record the command, date, answer, and sources when performing that new run.

**Special activity:** The requested `advice_threads` chunk count cannot be
reported from this repository because that starter corpus is absent. The 65
chunks in this project's corpus are a different measurement.

## Milestone 2: Questions and Acceptance Criteria

[questions.py](questions.py) stores the five questions already used in the
Evaluation Report, each with a short `expects` phrase. These were migrated after
the original evaluation; the phrases are retrospective checks. A matching phrase
is only a quick check, not proof that an answer is correct or supported.

[criteria.md](criteria.md) contains the three assignment-supplied criteria and
spaces for the two student-written criteria and all five rationales. The
assignment says the student must write the two additional criteria. Complete
those fields and resolve the documented refusal-wording difference before the
next evaluation. Review each criterion by asking another person to describe
exactly how they would test it from its sentence alone.

## Milestone 3: Chunking Decisions and Inspection

The current implementation uses `chunk_text()` in [chunk.py](chunk.py), with a
600-character target and 100-character overlap. It prefers readable boundaries
and protects tier sections and numbered lists. The earlier 300/50 configuration
split related recovery advice too aggressively, as described in Chunking
Strategy. This is an existing design decision, not a newly measured comparison
against the assignment's 800-character starter.

The stored `chunks.json` contains **65 chunks**, averaging **549.9 characters**, with a minimum of **157** and maximum of **851**. Protected blocks can exceed the 600-character target. These figures describe the stored output, not retrieval accuracy.

## Sample Chunks

These are verbatim stored chunks produced by `chunk_text()` through the
`chunk.py` pipeline. Each includes its source filename and chunk ID so it can be
checked against `chunks.json`. The filenames and surrounding labels are metadata;
they are not additional text inserted into the chunk.

### Sample 1: 01_001

Source: `documents/01_ratemyprofs_CS7641_Isbell.txt`. Function: `chunk_text()` in `chunk.py`.

```text
Professor: Isbell, Charles
Subject: CS 7641 (Machine Learning)
Rating: 4.5/5 stars
Review:
Isbell is one of the best ML professors at Tech. The course covers supervised learning, unsupervised learning, reinforcement learning, and neural networks comprehensively. Lectures are clear and he actually cares about student understanding. The midterm and final are fair but challenging — expect to struggle if you haven't internalized the math.
What makes this course work:
- Homework is practical (implement algorithms from scratch, not just use scikit-learn)
```

### Sample 2: 02_003

Source: `documents/02_ratemyprofs_CS7646_Bhatia.txt`. Function: `chunk_text()` in `chunk.py`.

```text
Difficulty: Medium (conceptually, not mathematically rigorous)
Grade: B+ (curved oddly — varies wildly by project)
The hidden challenge: Half your grade is a project where success depends on luck (market conditions) and code quality, not necessarily understanding
Recommendation: Only take if you're genuinely interested in finance ML. If you want solid ML education, take 7641 instead. If you want to build a portfolio project, this is the course for it.
---
Source: Rate My Professors
Date Retrieved: 2026-05-20
Class: CS 7646
Semester: Spring 2026
```

### Sample 3: 06_008

Source: `documents/06_blog_MastersProgram_CoursePlanning.txt`. Function: `chunk_text()` in `chunk.py`.

```text
The grad program is NOT like undergrad where you can recover with a last-minute grind. Concepts build incrementally. If you fall behind in week 2 of 7641, you'll be lost by midterm. Start assignments early. Attend lectures. Don't skip.
---
Source: Personal blog
Date: April 2026
```

### Sample 4: 09_004

Source: `documents/09_piazza_CS7641_StudyGuidance.txt`. Function: `chunk_text()` in `chunk.py`.

```text
You don't need to prove theorems. Example: knowing that gradient descent moves opposite the gradient and why that works. NOT: deriving the proof that gradient descent converges.
**Common mistakes students make:**
1. They memorize the algorithm but can't apply it to a new problem
2. They avoid the math entirely and just focus on code
3. They don't think about when/why an algorithm fails
**My advice:**
If you can explain an algorithm to a smart friend who's not in this class, you understand it enough for the exam. If you can only recite it, you're not ready.
```

### Sample 5: 09_005

Source: `documents/09_piazza_CS7641_StudyGuidance.txt`. Function: `chunk_text()` in `chunk.py`.

```text
If you can explain an algorithm to a smart friend who's not in this class, you understand it enough for the exam. If you can only recite it, you're not ready.
The homework is designed to teach understanding, not test memorization. Use it that way.
---
Source: Piazza (CS 7641 Course Forum)
Date: April 2026
```

**Inspection:** Sample 1 supports questions about Isbell's teaching and exams;
sample 2 supports the trading course's project risks and intended audience;
sample 3 supports early-work and attendance advice; samples 4 and 5 support
conceptual exam preparation. Sample 3 refers to "7641" without expanding the
course name, and sample 5 relies on its source metadata to identify the course.
The chunker therefore improves boundaries but does not make every chunk fully
self-contained. Use this limitation when writing your chunk criterion.

## Embedding Model

**Model used:** `all-MiniLM-L6-v2` from `sentence-transformers`.

I chose this model because it runs locally, does not require an embedding API key, is fast enough for repeated experimentation, and produces 384-dimensional embeddings that work well for small educational/advice corpora. The vector store is ChromaDB, stored locally in `chroma_db/`.

**Production tradeoff reflection:** If this were deployed for real users and cost were not a constraint, I would compare larger embedding models with better retrieval accuracy on nuanced advising questions. I would care about whether the model handles course codes, professor names, and short informal comments well. I would also weigh latency and hosting complexity: a local model is simple and private, but an API-hosted embedding model might produce better semantic matches and support future multilingual queries or longer chunks.

## Grounded Generation

**System prompt grounding instruction:** `query.py` uses a strict system prompt:

```text
Answer only from the retrieved document chunks provided in the user message.
Do not use outside knowledge, assumptions, or general advice.
If the retrieved chunks do not contain enough information to answer, respond exactly:
"I don't have enough information on that."
If retrieved chunks disagree, say that the sources disagree and explain only the disagreement visible in the chunks.
Cite chunk labels like [S1] or [S2] for every factual claim.
Do not cite a source unless it directly supports the sentence.
```

The generation step also has a retrieval-distance guard. If the top retrieved chunk has a distance above `0.55`, the system returns `I don't have enough information on that.` before calling Groq. This prevents unrelated questions, such as dining hall recommendations, from being answered with plausible but unsupported general knowledge.

**How source attribution is surfaced in the response:** Retrieved chunks are formatted as `[S1]`, `[S2]`, etc. inside the prompt, and the model is instructed to cite those labels. More importantly, the UI and CLI build a separate source list programmatically from Chroma metadata. That source list includes source filename, chunk id, and distance score, so attribution is visible even if the model forgets to name a source in the prose.

## Proposed Architecture with MCP

This diagram shows a proposed Model Context Protocol (MCP) integration. The
current app calls retrieval directly; an MCP client and server have not yet been
implemented. In this design, the backend always retrieves evidence before
generation, preserving the existing relevance gate.

```mermaid
flowchart TD
    User[User] --> UI[Gradio interface: app.py]
    UI --> Backend[Backend orchestration: query.py]
    Backend --> Client[MCP client]
    Client -->|Call search_courses with question and top_k| Server[MCP server]
    Server --> Tool[Course search tool: wraps retrieve]
    Tool --> Embed[MiniLM: embed question]
    Embed --> Store[(ChromaDB)]
    Store --> Rank[Course-code reranking]
    Rank -->|Chunks, metadata, distances| Server
    Server -->|Tool result| Client
    Client --> Gate{Best distance at most 0.55?}
    Gate -->|No| Refusal[Return insufficient-information response]
    Gate -->|Yes| Prompt[Build grounded prompt with source labels]
    Prompt --> LLM[Groq LLM]
    LLM --> Answer[Answer and programmatic source list]
    Answer --> UI
    Refusal --> UI

    Docs[Local documents] --> Ingest[Ingest and clean: ingest.py]
    Ingest --> Chunk[Chunk text: chunk.py]
    Chunk --> Index[MiniLM embedding and indexing]
    Index --> Store
```

The MCP server would expose a `search_courses(question, top_k)` tool backed by
`embed_retrieve.py`. Its result would contain the same chunk text, source
metadata, and distances that `retrieve()` currently returns. The backend would
use an MCP client to request that evidence, apply the distance gate, and pass
accepted context to the generation model. Source labels and the visible source
list would remain tied to the returned metadata.

MCP provides a common interface for accessing the search tool. MiniLM, ChromaDB,
chunking, and grounded generation retain their existing roles. The document
indexing path runs when building or updating the corpus; the question path runs
for each user request. This design keeps search mandatory, so it does not require
the LLM to decide whether to retrieve evidence.

## Evaluation Report

| # | Question | Expected answer | System response (summarized) | Retrieval quality | Response accuracy |
|---|----------|-----------------|------------------------------|-------------------|-------------------|
| 1 | Is CS 7641 worth taking if I'm on an industry track, and what should I expect? | 7641 is essential for industry ML roles; expect rigorous ML foundations, heavy math, difficult exams, and significant weekly workload. | The system said CS 7641 is worth taking for industry ML because it provides ML foundations and is necessary for ML roles. It described supervised/unsupervised/RL/neural nets, 8/10 difficulty, about 15 hrs/week, and emphasized conceptual understanding. Sources included `11_blog_7641_vs_6340.txt`, `04_reddit_gatechcs_gradcoursecomparison.txt`, and `08_reddit_CS7641_ExamTips.txt`. | Relevant | Accurate |
| 2 | What is the difference between CS 7641 and CS 6340, and which should I take first? | 7641 is ML/data-learning and more math-heavy/career-critical for ML; 6340 is broader AI/search/planning and lighter. Take 7641 first if industry ML is the goal, then 6340 as a complement. | The system said 7641 covers supervised, unsupervised, RL, neural networks, and deep learning, while 6340 focuses on AI topics like game AI, robotics, and classical AI. It recommended taking 7641 first and 6340 second depending on interests. | Relevant | Accurate |
| 3 | How do I recover if I bomb the first exam in CS 6505 Algorithms? | Form study groups, read CLRS proofs deeply, attend office hours, practice proofs/old exams, trust the curve, and decide whether dropping makes sense based on goals. | The system recommended study groups, deep CLRS proof reading, office hours, and not panicking about raw scores because the curve exists. It also noted conflicting student advice: one student dropped/retook, while another said pushing through created durable understanding. | Relevant | Accurate |
| 4 | What is the recommended course load strategy for a Master's student, and which courses should I prioritize? | Take 2 hard + 1 medium course per semester; prioritize CS 7641, then CS 6340 or CS 6200 depending on goals; avoid stacking CS 7641 + CS 6505 + CS 7646. | The system recommended 2 hard + 1 medium course per semester, prioritizing CS 7641, then domain/elective choices. It cited CS 6340 and CS 6200 as useful breadth/foundation courses and warned against CS 6505 + CS 7641 + CS 7646 together. | Relevant | Accurate |
| 5 | Which professors should I seek out for CS 7641 and CS 6340, and what are the downsides of other professors? | Seek Isbell for CS 7641 and Doroudi for CS 6340; Isbell is rigorous/fair and Doroudi is clear/well-paced. Bhatia/CS 7646 is described as disorganized with subjective grading. | The system said no specific professor was recommended for CS 7641 in the retrieved chunks and only identified Doroudi for CS 6340. It did not retrieve the Rate My Professors chunk that clearly recommends Isbell, and it did not discuss Bhatia's downsides. | Partially relevant | Inaccurate |

**Retrieval quality:** Relevant / Partially relevant / Off-target  
**Response accuracy:** Accurate / Partially accurate / Inaccurate

## Failure Case Analysis

**Question that failed:** Which professors should I seek out for CS 7641 and CS 6340, and what are the downsides of other professors?

**What the system returned:** The system answered that no specific professor was recommended for CS 7641 in the retrieved chunks. It identified Doroudi for CS 6340 but did not mention that the corpus has a direct Rate My Professors-style review recommending Isbell for CS 7641. It also did not retrieve the Bhatia review that discusses disorganized grading and subjective rubric issues.

**Root cause (tied to a specific pipeline stage):** This was a retrieval failure. The embedding search matched broad course-comparison chunks about CS 7641 vs CS 6340 more strongly than the shorter professor-review chunks. The query mixed several intents: identify recommended professors for two courses and describe downsides of other professors. Because the retriever uses one embedding query and top-k retrieval, it favored chunks about the course pair rather than separately retrieving professor-specific documents for Isbell, Doroudi, and Bhatia. Generation actually behaved correctly by refusing to invent unsupported professor recommendations; the missing information was caused upstream by retrieval.

**What you would change to fix it:** I would add metadata-aware retrieval for professor/course queries. If the query includes "professor" or asks "which professors," the retriever should boost Rate My Professors-style documents and maybe issue multiple subqueries: one for `CS 7641 Isbell`, one for `CS 6340 Doroudi`, and one for known downside terms such as "disorganized" or "grading." A hybrid BM25 + vector retrieval pass would also help because exact professor names and course codes matter more here than pure semantic similarity.

## Spec Reflection

**One way the spec helped you during implementation:** The planning document forced me to define the architecture before coding: ingestion, chunking, embedding, vector storage, retrieval, generation, and response attribution. That made it much easier to prompt AI tools for specific pieces instead of asking for a vague "RAG app." The evaluation questions in `planning.md` also gave me concrete acceptance tests, which revealed the chunk-size problem in the CS 6505 recovery query.

**One way the implementation diverged from the spec, and why:** The original spec used 300-character chunks with 50-character overlap and mentioned `mixtral-8x7b` for Groq generation. During testing, 300-character chunks were too small for recovery/advice posts, so I changed the implementation to 600-character chunks with 100-character overlap. I also used Groq's `llama-3.3-70b-versatile` because it was the recommended default for this milestone and produced stronger grounded answers than the older model choice in the initial diagram.

## AI Usage

**Instance 1**

- *What I gave the AI:* I gave the AI my `planning.md` retrieval approach and pipeline diagram, including the requirement to use `all-MiniLM-L6-v2`, ChromaDB, source metadata, and top-k retrieval.
- *What it produced:* It produced `embed_retrieve.py`, which loads `chunks.json`, embeds chunks, stores them in a persistent ChromaDB collection, and exposes a `retrieve()` function with distances and metadata.
- *What I changed or overrode:* I added cached/offline model loading so repeat runs do not stall on Hugging Face metadata checks. I also added course-code-aware candidate reranking and changed chunking from 300/50 to 600/100 after evaluation showed the CS 6505 recovery advice was split too thinly.

**Instance 2**

- *What I gave the AI:* I gave the AI the pipeline diagram, grounding requirement, desired answer-plus-source output format, and a Gradio skeleton for Milestone 5.
- *What it produced:* It produced `query.py` for Groq-backed grounded generation and `app.py` for a Gradio interface.
- *What I changed or overrode:* I made source attribution programmatic with `format_sources()` instead of relying only on the LLM to cite documents. I also added a relevance-distance guard so out-of-scope questions return `I don't have enough information on that.` before generation.

## Repo Layout

The pipeline runs in order: ingest → chunk → embed/store → retrieve → generate → UI.

| Path | Stage | What it does |
|------|-------|--------------|
| `documents/` | Data | The 12 source documents (`.txt`) listed in Document Sources. |
| `ingest.py` | Ingest | Loads and cleans documents, extracts metadata (course codes, professor, source, date), and writes `raw_documents.jsonl`. |
| `chunk.py` | Chunk | Splits cleaned text into 600/100 chunks, keeps tier lists and numbered lists intact, tags each chunk with course codes, and writes `chunks.json`. |
| `verify_chunks.py` | Check | Acceptance checks for chunking: document count, chunk-count range, metadata, tier preservation, overlap, and coverage. |
| `embed_retrieve.py` | Embed + retrieve | Embeds chunks with `all-MiniLM-L6-v2`, stores them in ChromaDB (`--build`), and exposes `retrieve()` with course-code reranking. |
| `query.py` | Generate | Runs retrieval, applies the relevance-distance guard, calls Groq for a grounded answer, and builds the source list (CLI). |
| `app.py` | UI | Gradio interface showing the answer, sources, and retrieved chunks. |
| `raw_documents.jsonl` | Generated | Raw document text saved by `ingest.py`, before cleaning. |
| `chunks.json` | Generated | Chunk text and metadata produced by `chunk.py`; input to `embed_retrieve.py`. |
| `chroma_db/` | Generated | Local vector store. Not committed; build with `python3 embed_retrieve.py --build`. |
| `planning.md` | Docs | Original spec and architecture diagram written before implementation. |
| `PROMPT_FOR_AI_MILESTONE4.md`, `PROMPT_FOR_AI_MILESTONE5.md` | Docs | Prompts given to AI tools to generate the retrieval and generation/UI code. |
| `MILESTONE4_RETRIEVAL_REVIEW.md`, `MILESTONE5_GENERATION_REVIEW.md` | Docs | Reviews of the AI-generated code for each milestone and what was changed. |
| `requirements.txt` | Setup | Python dependencies. |

If you edit the documents or the chunking settings, regenerate the downstream files in order:

```bash
python3 ingest.py
python3 chunk.py --output chunks.json
python3 verify_chunks.py
python3 embed_retrieve.py --build
```

## How To Run

1. Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

2. Add a Groq key to `.env`:

```bash
GROQ_API_KEY=gsk_your_real_key_here
```

3. Build the vector store (required after cloning — `chroma_db/` is generated locally and not committed):

```bash
python3 embed_retrieve.py --build
```

4. Run the CLI:

```bash
python3 query.py --question "Is CS 7641 worth taking for industry ML?"
```

5. Run the Gradio app:

```bash
python3 app.py
```

If the default Gradio port range is busy, run with an explicit port:

```bash
GRADIO_SERVER_PORT=9000 python3 app.py
```

## Demo Video Plan

The demo should show the Gradio interface and source list. I used `http://localhost:9000` when the default Gradio port range was unavailable.

Recommended demo flow:

1. Ask: `Is CS 7641 worth taking if I'm on an industry track?` Show that the answer cites retrieved chunks about 7641's ML foundation, difficulty, and industry relevance.
2. Ask: `How do I recover if I bomb the first exam in CS 6505?` Show that the answer cites the instructor-response chunk and recovery advice.
3. Ask: `Which professors should I seek out for CS 7641 and CS 6340?` Explain the failure: retrieval returns broad course-comparison chunks instead of the Isbell/Bhatia professor-review chunks.
4. Briefly scroll through this README's evaluation report and failure-case analysis.

## Repeated Evaluation: Before and After

`run_eval.py` implements the next evaluation unit for this project's layout:

```bash
/opt/anaconda3/bin/python run_eval.py --label before
# Diagnose the recorded misses, make one change, then:
/opt/anaconda3/bin/python run_eval.py --label after
```

Each execution asks all five questions three separate times through `query.ask()`.
There is no response cache; the cached embedding model only avoids reloading model
weights. Temperature remains 0, so identical answers alone do not imply caching.
Generation sends questions and retrieved excerpts to Groq and incurs the account's
applicable usage. Complete the student-authored criteria before recording a baseline.

Evidence is saved after each attempt to timestamped JSON and Markdown files in
`results/`. Each file captures full answers, sources, retrieved chunks, best distance,
gate decisions, elapsed time, model, threshold, criteria snapshot, and file hashes.
Errors remain visible and are not counted as successful answers. A successful-call
counter counts returned generation calls; it does not count failed HTTP attempts.
Five `OUT_OF_SCOPE` questions in `questions.py` run once through retrieval and the
gate with no generation calls, including when a question incorrectly passes the gate.

### Run Log Status

No new live evaluation has been recorded yet. The table below is a tracking table,
not measured evidence. The runner's local verification used mock responses in a
temporary directory and confirmed 15 independent calls and five local gate checks;
those mock outputs are not project evaluation results.

| Criterion | Target | Before: runs 1 / 2 / 3 | After: runs 1 / 2 / 3 | Verdict |
|---|---|---|---|---|
| 1. Retrieved chunks contain the answer | At least 4/5 | Pending | Pending | Pending |
| 2. Every answer names a source document | Every answer | Pending definition of source panel handling | Pending | Pending |
| 3. Gate stops out-of-corpus questions | At least 4/5 | Pending refusal wording decision | Pending | Pending |
| 4. Student chunk criterion | Student target required | Undefined | Undefined | Undefined |
| 5. Student chosen criterion | Student target required | Undefined | Undefined | Undefined |

### Judging the Captured Evidence

For criterion 1, read the retrieved chunks for every question and check whether
those chunks contain the information required for the whole answer. An `expects`
phrase match is a diagnostic, not a correctness score. For criterion 2, use the
agreed definition of source attribution and inspect the actual answers and source
lists. For criterion 3, count gate refusals with the required exact text; the same
single deterministic gate count belongs in all three run columns. Evaluate criteria
4 and 5 using the student's recorded targets and the saved chunks, timings, or
other relevant output. A target must hold in all three runs to receive MET.

Under the completed table, paste actual evidence for each criterion from the
saved report and name its producer: `query.py:ask()` for answers and source lists;
`embed_retrieve.py:retrieve()` and `query.py:has_relevant_context()` for gate
measurements; `run_eval.py:run_evaluation()` for timings and stored chunk lengths.
The runner writes full evidence blocks, but does not invent human judgments.

### Diagnosis and One Measured Change

For each MISSED criterion, record the failed question, actual output, responsible
stage, and mechanism. If the needed fact is absent from retrieved chunks, inspect
loading, chunking, embedding, and retrieval. If the fact is present but the answer
misstates it, inspect generation. Group related misses into a shared mechanism.
Preserve original criteria; place justified measurement revisions underneath them
with a reason. Do not lower a target to turn a miss into a pass.

The earlier Evaluation Report identifies professor-review retrieval as a possible
failure, but it is not a substitute for the new baseline. No new retrieval change
has been made for this unit yet. Choose one change from the new diagnosis, keep
the questions and criteria fixed, run `--label after`, and insert both measured
run logs here. State whether it helped using the recorded before/after counts.
