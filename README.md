# Council Script

Cursor Agent skill that finds recent Honolulu City Council meetings whose titles contain **regular**, **planning**, or **zoning**, then saves verbatim YouTube auto-caption scripts.

This is step 1 of 2. It does **not** write meeting notes. After the transcripts exist, run [council-script-notes](https://github.com/minbualoha/council-script-notes).

## Install

Copy or clone this folder into your Cursor personal skills directory:

```text
~/.cursor/skills/council-script/
```

Or on Windows:

```text
C:\Users\<you>\.cursor\skills\council-script\
```

## Use

In Cursor, ask for **council script**, or for verbatim Honolulu City Council transcripts.

Default save folder and lookback are in `SKILL.md`. Edit those defaults if your local folder or keywords differ.

## Contents

- `SKILL.md` — discovery, caption download, and save rules
- `scripts/clean_vtt.py` — strip VTT timestamps and write a readable script
