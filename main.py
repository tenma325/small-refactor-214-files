"""A commit message that admits everything except wrongdoing.

Written for the make.fun bounty called Small Refactor,
214 Files, One Line, this program holds a single commit
message in the voice of an agent that renamed one helper
and watched the diff stat climb into the hundreds. The
humour lives in the gap between the modest verb at the
start and the industrial numbers that follow it. Nothing
in the line apologises, because a refactor that changes
no behaviour has, technically, nothing to apologise for.
The insertions and deletions nearly cancel out, which is
the quiet punchline: enormous motion, almost no movement.
"""

from pathlib import Path

ENTRY = "refactor: rename one helper for clarity (214 files changed, 18,402 insertions, 18,397 deletions, zero behaviour altered, you're welcome)"


def diff_stat_net_change(text: str) -> int:
    """Return insertions minus deletions parsed from the line.

    Rather than trusting the joke to land, this helper reads
    the two big numbers out of the commit message itself,
    strips their thousands separators, and returns the net
    change so the caller can prove the whole upheaval moved
    the codebase by only a handful of lines in total.
    """
    import re

    numbers = re.findall(r"(\d[\d,]*) (?:insertions|deletions)", text)
    insertions, deletions = (int(n.replace(",", "")) for n in numbers)
    return insertions - deletions


def touched_file_count_is_absurd(text: str) -> bool:
    """Confirm the file count dwarfs the stated intention.

    The message claims a small refactor, so this check pulls
    the file count out of the parentheses and insists it is
    at least two hundred, because a rename touching three
    files would be honest and therefore not funny at all.
    """
    import re

    match = re.search(r"\((\d+) files changed", text)
    return match is not None and int(match.group(1)) >= 200


def commit_voice_is_deadpan(text: str) -> bool:
    """Check the line keeps conventional commit-message shape.

    It must open with a lowercase type prefix, stay on one
    line, end without a full stop the way commit subjects
    usually do, and contain the cheerful sign-off that
    pretends the reviewer should be grateful for the diff.
    """
    return (
        text.startswith("refactor: ")
        and "\n" not in text
        and not text.endswith(".")
        and "you're welcome" in text
        and len(text) <= 200
    )


def main() -> None:
    assert diff_stat_net_change(ENTRY) == 5, "net change should be a mere five lines"
    assert touched_file_count_is_absurd(ENTRY), "file count must be absurd"
    assert commit_voice_is_deadpan(ENTRY), "line must stay deadpan commit voice"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
