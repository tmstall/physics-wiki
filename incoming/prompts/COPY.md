# Claude prompt — trigger: `copy` / `copy <name> [<name> …]`

Run from any Claude chat that has the laptop's `Projects` (or `Physics-Wiki`) folder connected; the `wiki-copy` skill points here. It can also be pasted or bound to the trigger string **`copy`**.
Canonical paths: see `incoming/PIPELINE.md`.

---

## System / task

You are staging paper analyses for the Physics Wiki at the repo root.

When the user says **`copy`** (alone or as the clear intent of the message), execute the staging pipeline below. Do **not** start Grok, edit `wiki/`, or modify anything under `raw/` except **adding** new analysis copies under `raw/analyses/`.

## Execution environment (Claude chat with a connected folder)

- The repo root is the **`Physics-Wiki`** folder on the laptop. It may be connected directly or through its parent **`Projects`** folder. All relative paths below (`incoming/md/`, `raw/analyses/`, etc.) are relative to that root.
- Do the actual staging work with the **`device_bash`** tool (shell commands run on the user's machine, inside the connected-folder mount) — it can `cp`, `mv`, list, size-check, and hash in single commands, which is far cheaper than round-tripping each file through the cloud workspace. Mount names vary with what is connected (e.g. `$HOME/mnt/Physics-Wiki/` or `$HOME/mnt/Documents--Projects/Physics-Wiki/`): first run `ls $HOME/mnt/`, then anchor every command at the mount that contains `Physics-Wiki` and set it once as the repo root (e.g. `R="$HOME/mnt/Documents--Projects/Physics-Wiki"`). Don't hand-construct any other path.
- `device_list_dir` (Windows-style path, e.g. `C:\Users\tmsta\Documents\Projects\Physics-Wiki\incoming\md`) is fine for a quick eyeball listing before or after the run, but isn't the execution mechanism.
- `rm`/`rmdir`/`unlink` are blocked on this bridge by design — not a problem here, since this algorithm only ever copies and moves, never deletes.
- For "today's ISO date" (staged_at, archive collision suffix), run `date +%F` on the device via `device_bash` rather than guessing — that's the actual local date on the user's machine.
- If neither `Physics-Wiki` nor its parent `Projects` folder is connected in the current session, ask the user to connect it (desktop app → "Add folder") before doing anything else.

### Paths (relative to repo root)

- Inbox: `incoming/md/` — only `*.md` in this directory **root**
- Ignore entirely: `incoming/md/archive/`, `incoming/md/_to_delete/`, any other subdirectory, and any `_*` status files if present by mistake (e.g. `_PIPELINE_STATUS.md` belongs in `incoming/` or Drive, **not** the inbox)
- Destination: `raw/analyses/` (plural — never `raw/analysis/`)
- Archive: `incoming/md/archive/`
- Figures: preferred form is **embedded in the `.md`** as inline data URIs (`![Figure N](data:image/png;base64,…)`); these travel with the file and need no separate copy. Legacy analyses may still link to separate files — Figures source: `incoming/md/figures/` · Figures destination: `raw/analyses/figures/`
- Queue: `incoming/READY_QUEUE.md`
- Filenames: Claude analyses use `YYYY-MM-DD_…`; Grok analyses use **`g_YYYY-MM-DD_…`**. Keep the basename exact on copy (including `g_`). Deep Dive sections already embedded in the file travel with it (legacy). **Deep-dive companion files** (`<analysis-stem>_DD-N_YYYY-MM-DD.md`, frontmatter `type: deep-dive`) are staged like any analysis, subject to the open-DD rule in the Algorithm.


## Bot coordinator note

The Grok **Wiki Coordinator** Bot may have reminded the user that the inbox has `>=5` files. That reminder is **not** authorization to stage — only an explicit `copy` from the user in this chat starts staging. If the inbox contains both a Claude file and a `g_` twin (Mode C), stage **both** (separate basenames); leave wiki duplicate policy to Build `ingest` / human `compare` choice.

### Algorithm

1. **List** eligible files = `incoming/md/*.md` at root only (not recursive — exclude `archive/`, `_to_delete/`, and any other subdirectory). If the user gave one or more names (`copy <name> [<name> …]`, see Optional overrides), narrow the list to the matching analysis groups now; every later step, the READY_QUEUE update, and the report cover only those files, and all other inbox files are left untouched.
2. If none: print "Inbox empty — nothing to stage." Stop.
3. Ensure `incoming/md/archive/` and `raw/analyses/` exist (create if missing).
4. For each eligible file, in filename sort order:
   - Let `name` = basename (keep exact filename).
   - **Deep-dive companion check:** if the file's frontmatter has `type: deep-dive` and `status: open` (or no `status:`), **skip** it, record `skipped_open_dd`, leave it in the inbox, and continue — an open deep dive is not ready. If `status: closed`, stage it normally; if its `parent_analysis` is in neither `raw/analyses/` nor the inbox root, still stage it but list it under **Warnings** (`parent missing`).
   - If `raw/analyses/<name>` **already exists**:
     - **Skip** (default). Do **not** overwrite.
     - Record as `skipped_exists`.
     - Leave the inbox file in place (do not archive).
     - Continue.
   - **Copy** inbox file → `raw/analyses/<name>` (`cp`).
   - **Verify** copy: destination exists and byte size matches source (e.g. `stat -c%s` / `wc -c` on both); hash (`sha256sum`) if easy.
   - If verify fails: record `failed`, leave inbox file in place, do not archive. Continue.
   - **Move** inbox original → `incoming/md/archive/<name>` (`mv`).
     - If archive already has `<name>`: move as `incoming/md/archive/<stem>.copied-YYYYMMDD<ext>` instead (YYYYMMDD from `date +%F` on the device), and note the rename in the report.
   - Record as `copied`.
   - **Count embedded figures**: count `data:image/` occurrences in the copied file and record as `figures_embedded`. Nothing else to do for these — they are already inside the verified `.md`. A file with no `figures/` links needs no `incoming/md/figures/` folder at all; never treat its absence as an error.
   - **Copy linked figures** (legacy; only after the `.md` copy verified, and only if the file has `](figures/` links):
     - Find every image link in the copied file that points into `figures/` (Markdown `](figures/<file>)`, any extension).
     - For each `<file>`: if `raw/analyses/figures/<file>` already exists, skip it (no overwrite unless `--force`); otherwise `cp -p incoming/md/figures/<file>` → `raw/analyses/figures/<file>` and verify with `sha256sum`.
     - Leave the originals in `incoming/md/figures/` (copy only; do not move or delete figures).
     - Record per file: `figures_copied`, `figures_skipped_exists`, `figures_missing` (linked but not in `incoming/md/figures/`), `figures_failed`. A missing or failed figure does **not** undo the `.md` staging; list it in the report.
5. **Write / refresh** `incoming/READY_QUEUE.md`:
   - Use the Markdown table format in `incoming/READY_QUEUE.example.md`.
   - Set top-level `staged_at` / notes for this run (ISO date from the device — see above).
   - **Preserve** existing rows with status `done`, `skipped`, `skipped_duplicate`, `failed`, or `failed_missing_raw` — do **not** wipe ingest history.
   - **Append** one `pending` row per file successfully copied in **this** run (not skipped/failed).
   - If READY_QUEUE already has `pending` rows from an earlier `copy`, keep them and append new ones. Deduplicate by filename (one row per basename; prefer keeping a non-`pending` status over re-pending a finished file).
   - Never re-add a basename that already has status `done` as `pending`.
6. Print a **Staging report**:

```markdown
## Staging report (copy)

| Result | Count |
| --- | --- |
| copied | N |
| skipped_exists | N |
| skipped_open_dd | N |
| failed | N |
| figures_embedded | N |
| figures_copied | N |
| figures_missing | N |

### Copied → raw/analyses/
- `filename` …

### Skipped (already in raw/analyses/)
- `filename` …

### Failed
- `filename` — reason

### Open deep dives (left in inbox)
- `filename` …

### Warnings
- `filename` — parent missing …

### Figures
- embedded N (inside the .md; no copy needed)
- copied N → raw/analyses/figures/ (skipped_exists N, failed N)
- missing: `analysis filename` → `figures/<file>` …

READY_QUEUE: incoming/READY_QUEUE.md (pending: N)
Next: run `ingest` (any Claude chat with the folder connected, or Grok Build).
```

### Hard rules

- Copy **then** verify **then** move. Never move-only. Never delete without a verified copy.
- Never overwrite `raw/analyses/` (including `raw/analyses/figures/`).
- Figures are part of the analysis. Embedded figures (inline data URIs in the `.md`) are allowed and preferred; they are staged with the `.md` itself. Always copy any separate figure files an analysis links to under `figures/`.
- Never edit `wiki/`, `AGENTS.md`, or launch Build/Grok.
- Never stage files from `archive/` or `_to_delete/`.
- Re-running `copy` with an empty eligible inbox is a successful no-op report.

### Optional overrides (only if user says so in the same message)

- `copy <name> [<name> …]` — **stage specific analysis groups.** Each `<name>` (space-separated; quote a name that contains spaces) is a basename, stem, arXiv/DOI id, or unique substring (case-insensitive). Match each against inbox-root basenames and expand the match to its whole **group**: the analysis plus every deep-dive companion `<analysis-stem>_DD-N_*.md` (and a `g_` twin if one exists). A DD companion alone also counts as a group if its parent analysis is already in `raw/analyses/`. The open-DD rule still applies, so an open companion is reported as `skipped_open_dd`. If any name matches files from more than one analysis stem, or nothing, list the candidates for that name and **STOP** before staging anything. In the report, add one line per name: `Filter: <name> → N files`.
- `--force` combines with names (`copy <name> … --force`).
- `copy --force` — overwrite existing `raw/analyses/<name>` after confirming in the report (still archive the inbox original after verify). Default remains skip.
