---
license: mit
language: [ne, en]
task_categories: [token-classification, text-classification]
configs:
- config_name: default
  data_files:
  - split: train
    path: train.jsonl.gz
  - split: validation
    path: dev.jsonl.gz
  - split: test
    path: test.jsonl.gz
---
# Byapar Orders • 200,000 fictional messages
Chhatramani Yadav. Self-generated retail messages using the [seeded generator](https://github.com/chhatramani01/byapar-ai/blob/main/generate.py). No customer chats. 180,000 training, 10,000 development and 10,000 test. Each JSONL record contains an id, text, aligned whitespace tags, intent, items, nullable location and payment. Items describe mentioned products even for inquiries, edits and cancellations. Missing attributes are omitted. JSON arrays have one to three items.

The splits use different greetings, and test includes alternate item orders. Exact text duplicates are excluded. Shared templates, catalog and intent cues make the task easy. Single requests only. No multi-turn history, authentic seller data, validation by speakers, robust negation coverage or guarantee of plausible combinations. Use only as a bootstrap corpus. Avoid interpreting scores as commercial readiness.
