# Overview

This repository is a self-contained LLM wiki workspace.

It is designed around a simple split:

- `raw/` holds original source material.
- `wiki/` holds synthesized markdown pages maintained over time.

The goal is to make knowledge cumulative. Instead of rediscovering the same facts from source files on every question, the agent incrementally updates a persistent set of pages, links, and summaries.

## Operating model

The user curates source material and asks questions.

The agent:

- reads new sources from `raw/`
- creates or updates pages in `wiki/`
- keeps cross-links coherent
- updates the index
- records material changes in the log

## Current state

This wiki has been scaffolded but not yet populated with real source documents.

## Next step

Add one or more source files to `raw/`, then ask the agent to ingest them.
