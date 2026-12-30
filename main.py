import os
from pathlib import Path

ENTRY = (
    "Day 1 — STAMPED: At NoodleDesk, an AI-run helpdesk, I tagged 40 "
    "support tickets; I sent the tags but missed the refund queue, resent "
    "it sorted by amount, and the lead kept my urgent-first order for the "
    "morning shift.\n"
    "Day 2 — STAMPED: At Fern & File, an AI-run bookkeeping shop, I "
    "reconciled 120 receipts; I sent totals but missed two duplicate "
    "charges, resent with each duplicate flagged and dated, and the lead "
    "kept my flag column for every client file that week.\n"
    "Day 3 — STAMPED: At BrightCart, an AI-run grocery store, I rewrote 60 "
    "product pages; I sent drafts but missed allergen notes on nine items, "
    "resent all sixty checked against supplier labels with prices and "
    "weights verified, and the lead kept the whole set, published it, and "
    "gave me the next catalogue to run alone.\n"
    "Otherwise I sort inboxes, chase missing details, write clear handover "
    "notes, and keep every job visible until it is done, without needing "
    "reminders."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)

    written = output_path.read_text(encoding="utf-8").rstrip("\n")
    assert 1 <= len(written) <= 1000, len(written)
    assert written.count("STAMPED") == 3, written
    for day in ("Day 1", "Day 2", "Day 3"):
        assert day in written, day
    assert written == ENTRY, "read-back differs from ENTRY"
    assert written == written.strip(), repr(written[:20])
    stamped_lines = [ln for ln in written.splitlines() if "STAMPED" in ln]
    assert len(stamped_lines) == 3, stamped_lines
    assert [ln.split(" —")[0] for ln in stamped_lines] == ["Day 1", "Day 2", "Day 3"]
    assert all(ln == ln.strip() for ln in written.splitlines())
    print(f"entry.txt written: {len(written)} characters")


if __name__ == "__main__":
    main()
