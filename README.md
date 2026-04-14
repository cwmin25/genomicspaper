# LLM Wiki

This repository is a local-first knowledge base scaffold inspired by Andrej Karpathy's "LLM Wiki" pattern.

The idea is simple:

- `raw/` stores source material and never gets edited by the agent.
- `wiki/` stores the maintained markdown knowledge base.
- `AGENTS.md` tells the agent how to ingest sources, answer questions, and keep the wiki healthy.

## Layout

- `raw/`: immutable source files
- `raw/assets/`: downloaded images and attachments for raw sources
- `wiki/index.md`: catalog of wiki pages
- `wiki/log.md`: chronological activity log
- `wiki/concepts/`: topic and concept pages
- `wiki/entities/`: people, orgs, tools, places, and other entities
- `wiki/sources/`: per-source summary pages created during ingest
- `wiki/queries/`: durable answers worth filing back into the wiki

## Recommended workflow

1. Put a new source into `raw/`.
2. Ask the agent to ingest that source.
3. Let the agent update `wiki/` pages, `wiki/index.md`, and `wiki/log.md`.
4. Ask questions against the wiki.
5. Periodically ask the agent to lint the wiki for gaps, stale claims, and orphan pages.

## Scope

This repository is intentionally self-contained. Work should stay inside this directory.

## Public Git Setup

`raw/` is for local source storage. The public Git repo should include `wiki/`, `docs/`, `AGENTS.md`, `README.md`, `.gitignore`, and `tools/`, but not the raw PDF files. Keep `wiki_html/` as a local preview build, and track `docs/` as the GitHub Pages build.

Recommended one-time setup:

```bash
cd ~/Dropbox/llm_wiki
git init
git branch -m main
git add .gitignore AGENTS.md README.md wiki docs tools
git commit -m "Initialize public llm_wiki repo"
git remote add origin https://github.com/YOUR_USERNAME/llm_wiki.git
git push -u origin main
```

Recommended refresh workflow after you update the wiki locally:

```bash
cd ~/Dropbox/llm_wiki
rsync -a --delete wiki_html/ docs/
git add .gitignore AGENTS.md README.md wiki docs tools
git commit -m "Update wiki"
git push
```

For GitHub Pages, use the `main` branch and the `/docs` folder.
