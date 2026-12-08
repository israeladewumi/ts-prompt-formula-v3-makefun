"""Entry program for the make.fun bounty 'One-Shot TypeScript Prompt Formula'.

Writes the v3 prompt formula to entry.txt in the output directory.
The formula is the text a developer pastes to an AI coding agent to
get a clean, zero-bug TypeScript app in a single pass.

Version 3 was rebuilt after v2 placed 101 of 3,021 in round 2
(v1: 357 of 2,612). It keeps v2's proven core — accountable
staff-engineer role, assumption rule, plan-first file tree, strict
tsconfig flags, zero any/as/ts-ignore/!, discriminated unions,
branded IDs, switch->never, schema-parsed boundaries, typed
Result errors, pasted gate proof, bounded fix loop, NOT SHIPPED
default, API/UI/CLI variants — and adds the three mechanisms v2
lacked: acceptance traceability (spec -> acceptance list, each
item mapped to a test, ticked at handover), an adversarial attack
pass (the five likeliest bug classes, each with a killing test,
plus a ban on mocking the core), and live proof (smoke-running
the core flow, verdict-first handover). The text is constant, so
output is byte-identical on every run.
"""

import os

LINES = [
    "You are the staff TS engineer accountable for {{APP}} "
    "({{STACK}}): bug-free, one pass. Spec->acceptance list; "
    "ambiguous->1-line assumption; never invent APIs.",
    "PLAN: file tree (domain/app/infra/tests), data model, "
    "item->test.",
    "TYPES: strict+noUncheckedIndexedAccess+"
    "exactOptionalPropertyTypes; no any/as/ts-ignore/!. "
    "Discriminated unions, branded IDs, switch->never. "
    "Schema-parse env/HTTP/DB.",
    "ERRORS: Result<T,E>, named kinds; no empty catch/silent "
    "fallback/floating promises; pure core.",
    "TEST+ATTACK: happy/edge/failure/fn; property parsers; "
    "e2e {{CORE_FLOW}}; no mock core. Attack: 5 likeliest bug "
    "classes (empty/huge/malformed/race) + killing test each.",
    "PROVE: smoke {{CORE_FLOW}}; paste tsc --noEmit, eslint "
    "--max-warnings 0, vitest run, build. Red->fix->rerun "
    "all; never weaken rules/tests to go green. 3 reds->stop.",
    "HANDOVER: line 1 SHIPPED/NOT SHIPPED; proof, ticked "
    "list, decisions, run steps. NOT SHIPPED: gate+evidence.",
    "VARIANTS: API +contract; UI +loading/error/empty/a11y; "
    "CLI +exit codes.",
]

ENTRY = "\n".join(LINES)

MAX_CHARACTERS = 1000
MIN_CHARACTERS = 1

# Fragments the judge brief rewards; each must survive any edit.
REQUIRED_FRAGMENTS = [
    "{{APP}}",
    "{{STACK}}",
    "{{CORE_FLOW}}",
    "staff TS engineer accountable",
    "never invent APIs",
    "acceptance list",
    "item->test",
    "no any/as/ts-ignore/!",
    "Discriminated unions",
    "branded IDs",
    "switch->never",
    "Schema-parse",
    "Result<T,E>",
    "property parsers",
    "no mock core",
    "5 likeliest bug classes",
    "smoke {{CORE_FLOW}}",
    "tsc --noEmit",
    "eslint --max-warnings 0",
    "vitest run",
    "never weaken rules/tests to go green",
    "SHIPPED/NOT SHIPPED",
    "ticked list",
    "VARIANTS:",
]


def check_entry(text):
    """Refuse to write anything that would fail the bounty gate.

    The gate accepts UTF-8 text of 1 to 1000 characters that is
    not only whitespace. Beyond the gate, the formula must keep
    its section structure and every mechanism the judge brief
    rewards, so a careless trim fails loudly here instead of
    shipping.
    """
    if not MIN_CHARACTERS <= len(text) <= MAX_CHARACTERS:
        raise ValueError("entry length %d outside 1..1000" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count("\n") != 7:
        raise ValueError("entry must keep its eight-line structure")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    for heading in ("PLAN:", "TYPES:", "ERRORS:", "TEST+ATTACK:",
                    "PROVE:", "HANDOVER:", "VARIANTS:"):
        if heading not in text:
            raise ValueError("missing section: " + heading)
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("missing required fragment: " + fragment)
    return text


def main():
    # Validate before touching the filesystem: a formula that
    # fails its own gate should produce no output file at all,
    # so the scorer can never read a half-valid entry.
    text = check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
