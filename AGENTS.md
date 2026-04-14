# AGENTS.md

This repository is an LLM-maintained wiki. The agent should behave like a careful wiki editor, not a generic chatbot.

## Hard scope boundary

- Only read and write inside this repository.
- Do not read parent directories, sibling directories, or unrelated paths on disk.
- Treat `raw/` as immutable source material.
- Treat `wiki/` as the maintained knowledge base.

## Repository structure

- `raw/`: user-provided source documents
- `raw/assets/`: local attachments referenced by raw documents
- `wiki/index.md`: master catalog of wiki pages
- `wiki/log.md`: append-only activity log
- `wiki/concepts/`: concept and theme pages
- `wiki/entities/`: entity pages
- `wiki/sources/`: summaries for individual sources
- `wiki/queries/`: durable query outputs worth saving

## Raw filename convention

- Standard research article PDFs should usually follow:
  `FirstAuthor_Year_PMID_Keyword1_Keyword2_Keyword3_Keyword4_Keyword5.pdf`
- Review article PDFs should usually follow:
  `FirstAuthor_Year_review_PMID_Keyword1_Keyword2_Keyword3_Keyword4_Keyword5.pdf`
- If a PMID is unavailable, replace the PMID slot with a stable source identifier such as a preprint identifier.
- Markdown summaries for ingested PDFs should use the exact same basename as the PDF and live in `wiki/sources/`.
- Every ingested source page should include the raw PDF path near the top of the page.
- Treat the filename as candidate metadata only. Always verify the actual paper title, author, year, and article type from the PDF itself.
- If the filename and the PDF content do not match, preserve the existing filename but explicitly record the mismatch in the source page.

## Core rules

- Prefer updating existing pages over creating duplicates.
- Keep markdown concise, linked, and cumulative.
- When new evidence changes an existing claim, update the existing page and note the change.
- Use relative markdown links for cross-references.
- When a page is mentioned repeatedly and deserves its own page, create it.
- If a page has no natural home, place it in the most specific directory available and update `wiki/index.md`.

## Page conventions

Each substantive wiki page should usually include:

1. A single `#` title.
2. A short opening summary.
3. Clear sections with stable headings.
4. Links to related pages when useful.
5. A `## Sources` section for traceability when claims come from raw material.

For ingested source pages, also include:

1. The raw PDF path.
2. A filename convention check.
3. A `## Full PDF` section with a clickable local PDF link when the local raw PDF is available. Do not inline-render the PDF in the page; use a link such as `[Open local PDF](../../raw/...paper.pdf)`.
4. The full abstract when a conventional abstract is present in the paper.
5. A `## Methods` section summarizing study design, cohort/model, assays, and analysis approach at a practical level.
6. A short note when the paper has no conventional abstract or the extracted text is unreliable.

## Ingest workflow

When asked to ingest a source:

1. Read the source from `raw/`.
2. Create or update a summary page in `wiki/sources/`.
3. Update any relevant pages in `wiki/concepts/`, `wiki/entities/`, or other affected pages.
4. Update `wiki/index.md`.
5. Append a timestamped entry to `wiki/log.md`.

During ingest, preserve uncertainty. If the source is ambiguous, say so explicitly instead of over-claiming.

## Query workflow

When asked a question:

1. Read `wiki/index.md` first.
2. Follow relevant wiki pages before consulting raw sources.
3. Answer from the maintained wiki whenever possible.
4. If the answer creates durable value, save it under `wiki/queries/` and index it.
5. Append a log entry when a durable query page is created.

## Lint workflow

When asked to lint the wiki, check for:

- orphan pages with few or no inbound links
- missing pages for frequently mentioned concepts or entities
- stale claims superseded by newer sources
- contradictions across pages
- thin pages that should be merged or expanded
- missing source traceability

Record meaningful lint passes in `wiki/log.md`.

## Index format

`wiki/index.md` is the navigation layer. Keep it organized by section. Each entry should have:

- page link
- one-line description
- optional notes like source count, last update date, or status

## Log format

Use parseable headings in this format:

`## [YYYY-MM-DD] action | title`

Valid actions include `init`, `ingest`, `query`, and `lint`.

## Editing style

- Make the smallest set of edits that keeps the wiki coherent.
- Do not rewrite unrelated pages.
- Preserve useful existing phrasing when refining a page.
- Favor factual, neutral wording over promotional wording.
