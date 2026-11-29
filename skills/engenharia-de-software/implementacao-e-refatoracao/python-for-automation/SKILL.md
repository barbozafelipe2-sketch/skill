# SKILL-SL-076 — Python for Automation

- **ID:** SKILL-SL-076
- **Fonte:** Skills Library (Hermes) — manual local `Python for Automation`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Automate repetitive, rule-bound, verifiable work with small, single-purpose Python scripts — standard library first, deterministic, idempotent, with dry-run safety and independent verification — so the script itself serves as a re-readable, re-runnable audit artifact.

## Quando usar (gatilho)
- A task reaches its third repetition (media stitching with ffmpeg, Drive sync trackers, inventory sweeps, checksum audits)
- Work must be exact, repeatable, and re-runnable across thousands of files or deterministic media pipelines
- A controlled comparison is needed where only one variable may differ between outputs

## Quando NÃO usar
- A job that must live inside the deployed web stack — that belongs in JavaScript (see the sibling skill `javascript-for-automation`)
- A one-line shell pipeline run once — it is not improved by becoming a script (both cases from Limites e riscos below)
- Work that is not repetitive, rule-bound and verifiable — the Propósito above scopes this skill to that kind of work

## Entradas
- Job stated in one sentence with its inputs and outputs
- Input files/directories on disk (to be listed from the filesystem, not assumed from the brief)
- Required binaries/tools (e.g., ffmpeg/ffprobe) and interpreter availability to probe
- Credentials, if any, via environment variables or the approved credential store only

## Saídas
- Script file with header comment (job, inputs, outputs), filed with the project
- Job outputs in `~/workspace/` with dated, findable names
- End-of-job run log line: inputs processed, outputs created (paths), skipped (count + reasons), failed (count + first error), verification result

## Procedimento
1. Write the job in one sentence with its inputs and outputs (e.g., "Read the 12 clip files, output one stitched MP4 plus a view copy, in the same folder").
2. Probe the environment: check the interpreter (`python3 --version`), required binaries (`ffmpeg -version`), and that input files exist — before writing logic. List inputs from the filesystem; if the folder holds 11 clips where the brief said 12, stop and say so.
3. Sketch the data flow: inputs → transformations → outputs → verification. For media, probe durations with `ffprobe`, compute offsets, and generate filter graphs programmatically instead of hand-writing them.
4. Write the script with `pathlib` and `subprocess`: use argument lists, never shell string interpolation, for external commands; capture output; handle non-zero exits with the error shown. Choose fail-fast versus continue-on-error per job, in advance: pipelines where step N feeds step N+1 stop at the first failure; audits/sweeps continue and collect every failure for the report.
5. Add the safety rails: existence checks, `--dry-run` where destructive, explicit output paths under `~/workspace/` (scratch in `/tmp` only for throwaway intermediates), deterministic processing order (sorted inputs, fixed parameters).
6. Run on the smallest real slice (one clip, one page, one row — use `--limit N`). Inspect the actual output artifact — open the frame, read the file — not just the exit code.
7. Run the full job in the background if it is long, logging to a file, so completion can be confirmed and the log audited afterwards.
8. Verify independently: confirm the outcome by a different route (re-list the folder, re-probe the file, count the rows). The script's own success message is not verification.
9. File the script with the project: name, date, and a header comment stating the job, inputs, and outputs.
10. Retire or promote deliberately: a one-off script that ran three times has become infrastructure — give it the full treatment (header, dry-run, logging) or delete it honestly.

## Ferramentas/permissões
- Python 3 standard library first (`pathlib`, `json`, `csv`, `subprocess`, `hashlib`, `urllib`, `zoneinfo`)
- ffmpeg/ffprobe as subprocesses for media work
- Secrets only from environment variables or approved credential store — never hardcoded, committed, or printed in logs

## Limites e riscos
- Standard library first: every external dependency is a future breakage and an install step on a fresh machine
- Never write outputs over inputs; in-place change is a deliberate, dry-run-gated exception
- Never trust the exit code alone — re-probe outputs (an interrupted encode can leave a corrupt MP4)
- Convert time deliberately between UTC and America/New_York using `zoneinfo`, never hand offsets
- AI-written scripts need review: plausible-but-wrong flags and silent edge-case failures are common, so small-slice testing and independent verification are mandatory
- A job that must live inside the deployed web stack belongs in JavaScript; a one-line shell pipeline run once is not improved by becoming a script

## Critérios de aceite
- Job written in one sentence with inputs and outputs
- Environment probed: interpreter, binaries, input files listed from disk
- Inputs exist and were listed, not assumed
- Fail-fast vs continue-on-error chosen per job and stated
- Destructive steps have `--dry-run` and a small-slice test
- No secrets in code or logs
- External commands built as argument lists, outputs captured, errors surfaced
- Processing order deterministic (sorted inputs, fixed parameters)
- Outputs land in `~/workspace/` with dated, findable names
- Independent verification planned and performed (re-list, re-probe, recount)

## Evidências e testes
- The checks above are specified in the origin skill; they were not re-executed in this audit — status remains DOCUMENTED, not a certified capability
- Evidence a run of this skill produces: the inspected smallest-real-slice output artifact (step 6), the end-of-job run log line with the verification result (Saídas), and the independent verification by a different route — re-list, re-probe, recount (step 8)
