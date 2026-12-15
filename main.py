import os

ENTRY = 'Google Sheets, paste in E1 — spills a customer leaderboard from raw sales A:C:\n=QUERY(A2:C,"select A,sum(C),count(B) where A is not null group by A order by sum(C) desc label A \'Customer\',sum(C) \'Revenue\',count(B) \'Orders\'",0)\nExample A Customer|B Order|C Amount: Maya|1001|120; Leo|1002|80; Maya|1003|30; Leo|1004|45; Ana|1005|200\nResult from E1: Customer|Revenue|Orders / Ana|200|1 / Maya|150|2 / Leo|125|2\nWhen to use: month-end order dumps — one cell replaces a pivot plus revenue totals, order counts, biggest-first sorting and refreshing; new A:C rows rebuild it automatically.\nChecklist: totals low — amounts as text: reformat C as number (watch $ signs/spaces). Customer missing — blank A is skipped; name every row. Orders undercounted — count(B) ignores blank B; give every sale an ID. New rows ignored — range capped A2:C500; keep A2:C open-ended. Paste rejected — semicolon locales need ; between QUERY arguments; commas inside quotes stay commas.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
