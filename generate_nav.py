#!/usr/bin/env python3
"""Generate the nav section for mkdocs.yml by scanning actual study files."""

from pathlib import Path

DOCS = Path(__file__).parent / "docs" / "studies"

STUDIES = [
    # (slug, short_title, arc_name, arc_comment)
    ("atone-01-blood-application-chattat", "01 -- Blood Application in the Chattat", "Part 1 -- The Sacrificial System", "Part 1: The Sacrificial System"),
    ("atone-02-hilasterion-propitiation", "02 -- Hilasterion: Propitiation or Expiation?", "Part 1 -- The Sacrificial System", None),
    ("atone-03-outside-the-gate", "03 -- Outside the Gate: Hebrews and the Chattat", "Part 1 -- The Sacrificial System", None),
    ("atone-04-asham-guilt-offering", "04 -- The Asham (Guilt Offering)", "Part 1 -- The Sacrificial System", None),
    ("atone-05-servant-asham-isaiah-53", "05 -- The Servant's Death as Asham (Isa 53)", "Part 1 -- The Sacrificial System", None),
    ("atone-06-asham-in-the-nt", "06 -- The Asham's Invisibility in the NT", "Part 1 -- The Sacrificial System", None),

    ("atone-07-blessing-curse-covenant", "07 -- The Blessing-Curse Covenant", "Part 2 -- Covenant and Curse", "Part 2: Covenant and Curse"),
    ("atone-08-galatians-curse-to-adoption", "08 -- Galatians 3: Curse to Adoption", "Part 2 -- Covenant and Curse", None),
    ("atone-09-hanging-on-a-tree", "09 -- Hanging on a Tree", "Part 2 -- Covenant and Curse", None),

    ("atone-10-priestly-garments-sin-bearing", "10 -- Priestly Garments and Sin-Bearing", "Part 3 -- Priestly Ministry", "Part 3: Priestly Ministry"),
    ("atone-11-christs-intercession", "11 -- Christ's Present Intercession", "Part 3 -- Priestly Ministry", None),
    ("atone-12-hebrews-9-10-argument", "12 -- Hebrews 9-10: The Complete Argument", "Part 3 -- Priestly Ministry", None),

    ("atone-13-isaiah-53-frameworks", "13 -- Isaiah 53: Woven Frameworks", "Part 4 -- NT Convergence Passages", "Part 4: NT Convergence Passages"),
    ("atone-14-peter-atonement-layers", "14 -- Peter's Atonement Layers (1 Peter)", "Part 4 -- NT Convergence Passages", None),
    ("atone-15-romans-3-structure", "15 -- Romans 3:21-26: Theological Structure", "Part 4 -- NT Convergence Passages", None),

    ("atone-16-justification-frameworks", "16 -- Which Frameworks Ground Justification?", "Part 5 -- Integration and Application", "Part 5: Integration and Application"),
    ("atone-17-doa-integration", "17 -- The Day of Atonement Integration", "Part 5 -- Integration and Application", None),
    ("atone-18-assurance-prayer-repentance", "18 -- Assurance, Prayer, and Repentance", "Part 5 -- Integration and Application", None),
    ("atone-19-sin-path-two-goats", "19 -- The Complete Path of Sin and the Two Goats", "Part 5 -- Integration and Application", None),
]

RAW_DATA_LABELS = {
    "concept-context.md": "Concept Context",
    "existing-studies.md": "Existing Studies",
    "grammar-references.md": "Grammar References",
    "greek-parsing.md": "Greek Parsing",
    "hebrew-parsing.md": "Hebrew Parsing",
    "naves-topics.md": "Nave's Topics",
    "parallels.md": "Cross-Testament Parallels",
    "strongs-lookups.md": "Strong's Lookups",
    "verse-context.md": "Verse Context",
}

def generate():
    lines = []
    lines.append("  - Studies:")
    current_arc = None

    for slug, title, arc, arc_comment in STUDIES:
        study_dir = DOCS / slug
        prefix = f"studies/{slug}"

        if arc != current_arc:
            current_arc = arc
            lines.append("")
            if arc_comment:
                lines.append(f"    # ── {arc_comment} ──")
            lines.append(f'    - "{arc}":')
            lines.append("")

        lines.append(f'      - "{title}":')
        lines.append(f"        - {prefix}/conclusion-simple.md")
        lines.append(f"        - Conclusion: {prefix}/CONCLUSION.md")
        lines.append(f"        - Analysis: {prefix}/03-analysis.md")
        lines.append(f"        - Verses: {prefix}/02-verses.md")
        if (study_dir / "04-word-studies.md").exists():
            lines.append(f"        - Word Studies: {prefix}/04-word-studies.md")
        lines.append(f"        - Topics: {prefix}/01-topics.md")
        lines.append(f"        - Research Scope: {prefix}/PROMPT.md")
        if (study_dir / "00-references.md").exists():
            lines.append(f"        - References: {prefix}/00-references.md")

        raw_dir = study_dir / "raw-data"
        if raw_dir.is_dir():
            raw_files = sorted(raw_dir.glob("*.md"))
            if raw_files:
                lines.append("        - Raw Data:")
                for rf in raw_files:
                    label = RAW_DATA_LABELS.get(rf.name, rf.stem.replace("-", " ").title())
                    lines.append(f'          - "{label}": {prefix}/raw-data/{rf.name}')

    return "\n".join(lines)

if __name__ == "__main__":
    print(generate())
