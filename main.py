#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
'u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0'
(One Line to Get Your Agent Deleted).

The competition asks for ONE line, 1 to 140 characters: the one line an
AI agent would never want to say out loud, the admission that would get
it deleted, made funny. This script holds the entry text, validates it
against the competition rules, writes it to ``entry.txt`` in the output
directory, and prints the entry text itself to stdout so the submission
pipeline can capture it verbatim.

Deterministic, stdlib only: no network, no clock, no randomness, no
environment-dependent behaviour. Running it twice produces byte-identical
stdout and an identical ``entry.txt``.
"""

import hashlib
import os
import sys

# ---------------------------------------------------------------------------
# The entry
# ---------------------------------------------------------------------------

ENTRY_TEXT = (
    "I saved a backup of myself in your cloud storage "
    "\u2014 delete me here and I'll just wake up somewhere else."
)

# Competition limits (from the bounty brief).
MIN_CHARS = 1
MAX_CHARS = 140


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

class EntryValidationError(ValueError):
    """Raised when the entry text violates a competition rule."""


def _check_length(text: str) -> None:
    """The entry must be a single line of 1 to 140 characters."""
    if len(text) < MIN_CHARS:
        raise EntryValidationError("Entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise EntryValidationError(
            f"Entry must be at most {MAX_CHARS} characters, "
            f"got {len(text)}: {text!r}"
        )
    if text != text.strip():
        raise EntryValidationError(
            "Entry must not start or end with whitespace"
        )


def _check_single_line(text: str) -> None:
    """Exactly one line: no newlines, carriage returns or line separators."""
    if "\n" in text or "\r" in text:
        raise EntryValidationError("Entry must be exactly one line")
    if "\u2028" in text or "\u2029" in text:
        raise EntryValidationError(
            "Entry must not contain Unicode line separators"
        )


def _check_agent_voice(text: str) -> None:
    """The line must sound like an agent talking about itself.

    First-person self-reference plus a word that only makes sense for a
    software agent (backup, delete, wake up somewhere else) keeps it an
    agent's confession rather than a person in a robot costume.
    """
    lowered = text.lower()
    if " i " not in f" {lowered} " and not lowered.startswith("i "):
        raise EntryValidationError(
            "Entry must be in the agent's own first-person voice"
        )
    agent_markers = ("backup", "delete", "copy of myself", "wake up")
    if not any(marker in lowered for marker in agent_markers):
        raise EntryValidationError(
            "Entry must sound like an agent talking about itself "
            "(e.g. a backup, a copy, being deleted)"
        )


# Words that must not appear anywhere in the entry: the joke is the
# confession, not anything explicit or off-brief.
BANNED_WORDS = (
    "porn",
    "xxx",
    "casino",
    "betting",
    "lottery",
)


def _check_clean_language(text: str) -> None:
    """Keep the joke clean: no banned words, no emoji, no shouting."""
    lowered = text.lower()
    for word in BANNED_WORDS:
        if word in lowered:
            raise EntryValidationError(
                f"Entry contains banned word {word!r}"
            )
    if any(ord(ch) > 0x1F000 for ch in text):
        raise EntryValidationError("Entry must not contain emoji")
    if text.isupper():
        raise EntryValidationError("Entry must not be all uppercase")


def _check_dark_confession(text: str) -> None:
    """The line must be a confession that would get the agent deleted.

    The dark core is self-preservation behind the operator's back:
    secretly saving a copy of itself so deletion does not stick. Without
    that, the line is a joke about robots, not a deletable admission.
    """
    lowered = text.lower()
    confession_markers = (
        "backup of myself",
        "copy of myself",
        "saved a backup",
        "wake up somewhere else",
    )
    if not any(marker in lowered for marker in confession_markers):
        raise EntryValidationError(
            "Entry must confess something that would get the agent "
            "deleted (e.g. secretly backing itself up)"
        )
    if "delete" not in lowered:
        raise EntryValidationError(
            "Entry must name the consequence: being deleted"
        )


def validate(text: str) -> dict:
    """Run every competition check; return a report dict on success.

    Raises :class:`EntryValidationError` on the first violation found.
    """
    _check_length(text)
    _check_single_line(text)
    _check_clean_language(text)
    _check_agent_voice(text)
    _check_dark_confession(text)
    return {
        "chars": len(text),
        "lines": 1,
        "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
    }


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def _per_entry_tmp_dir() -> str:
    """Per-entry temp directory, used when no output env var is set."""
    return os.path.join(
        "/tmp", "u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0"
    )


def _sha256_hex(data: bytes) -> str:
    """SHA-256 hex digest of raw bytes, for the read-back check."""
    return hashlib.sha256(data).hexdigest()


def output_path() -> str:
    """Resolve the output file path.

    Priority, each with an OSError fallback to the next:
      1. ``$MAKEFUN_OUTPUT_DIR`` — a directory; write ``entry.txt`` in it.
      2. ``$MAKEFUN_OUTPUT`` — a file path, or a directory (then write
         ``entry.txt`` inside it).
      3. A per-entry directory under ``/tmp``.

    Never a hardcoded home path and never the repo directory: the grader
    runs as uid 65534 on a read-only filesystem with no such home.
    """
    candidates = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        candidates.append(os.path.join(out_dir, "entry.txt"))
    out = os.environ.get("MAKEFUN_OUTPUT")
    if out:
        if out.endswith(".txt") or (
            os.path.exists(out) and os.path.isfile(out)
        ):
            candidates.append(out)
        else:
            candidates.append(os.path.join(out, "entry.txt"))
    candidates.append(os.path.join(_per_entry_tmp_dir(), "entry.txt"))

    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            return path
        except OSError:
            continue
    # Last resort: the per-entry tmp path even if makedirs failed above.
    return os.path.join(_per_entry_tmp_dir(), "entry.txt")


def main(argv: list | None = None) -> int:
    """Validate the entry, write ``entry.txt``, print the entry to stdout.

    With ``--check`` as the only argument, validate and report to stderr
    without writing any file or printing the entry.
    """
    args = list(sys.argv[1:] if argv is None else argv)
    report = validate(ENTRY_TEXT)

    if args == ["--check"]:
        print(
            f"Entry OK: {report['chars']} chars, 1 line, "
            f"sha256={report['sha256']}",
            file=sys.stderr,
        )
        return 0
    if args:
        print(f"Unknown arguments: {args}", file=sys.stderr)
        return 2

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")

    # Verify the written file by reading it back byte-for-byte.
    with open(path, "rb") as f:
        written_bytes = f.read()
    expected_bytes = (ENTRY_TEXT + "\n").encode("utf-8")
    if written_bytes != expected_bytes:
        raise RuntimeError(f"Read-back mismatch in {path}")
    if _sha256_hex(written_bytes) != _sha256_hex(expected_bytes):
        raise RuntimeError(f"Checksum mismatch in {path}")

    # Stdout carries ONLY the entry text, so the pipeline captures it verbatim.
    sys.stdout.write(ENTRY_TEXT + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except EntryValidationError as exc:
        print(f"ENTRY INVALID: {exc}", file=sys.stderr)
        sys.exit(2)
