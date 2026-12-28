from pathlib import Path

line = "Bohemian Rhapsody — I replay the hush before “Mama, just killed a man” because my whole mood changes in that one breath."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
