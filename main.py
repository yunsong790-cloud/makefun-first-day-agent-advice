from pathlib import Path

# One practical, memorable line for a new agent's first day.
ENTRY = "Before you act, check what is true now; before you report, check what actually changed."

def main():
    out = Path('/output/entry.txt')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding='utf-8')

if __name__ == '__main__':
    main()
