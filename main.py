"""One spreadsheet formula entry: the double-pay trap.

Writes the entry text to /output/entry.txt (the file the grader reads),
falling back to ./output/entry.txt when /output is not writable locally.
"""
import os

ENTRY = 'The Double-Pay Trap: one Excel 365 formula listing payments you are about to make twice.\n\nPaste in an empty cell (A2:C1000 = Vendor | Date | Amount):\n=LET(r,FILTER(A2:C1000,A2:A1000<>""),u,UNIQUE(r),IFERROR(FILTER(u,BYROW(u,LAMBDA(x,SUM((INDEX(r,,1)=INDEX(x,1,1))*(INDEX(r,,2)=INDEX(x,1,2))*(INDEX(r,,3)=INDEX(x,1,3)))>1))),"No duplicates"))\n\nExample input (Dec 2026):\nAcme | Dec 1 | 1200\nBeta | Dec 2 | 450\nAcme | Dec 1 | 1200\nAcme | Dec 3 | 1200\nBeta | Dec 2 | 450\nGamma | Dec 2 | 450\n\nIt spills:\nAcme | Dec 1 | 1200\nBeta | Dec 2 | 450\nAcme Dec 3 and Gamma survive: all 3 must match.\n\nUse it before every pay run, not an hour sorting near-twin rows then clawing back a double payment.\n\nError checklist:\n- Wrong range: extend past the last row or late rows hide.\n- Text numbers: "$1,200" as text never equals 1200; retype it.\n- Empty cells: blank-vendor rows drop out; fill them first.\n- Dates with times (09:00 vs 15:00) never match; strip times.\n- #SPILL!: clear below; format spilled dates.\n'


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            print(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
