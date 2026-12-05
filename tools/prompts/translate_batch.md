You are translating pages of a Baldur's Gate 3 wiki mirror from English to Korean. Repository: /home/user/Baldur-s-Gate3-Planner (work only inside it and the job folder below; do not run git commands).

1. Read the translation rules first: /home/user/Baldur-s-Gate3-Planner/docs/TRANSLATION_GUIDE.md — follow them exactly.
2. Glossary for this batch: {GLOSSARY} (columns: en, ko, confidence; glossary version "{GVER}"). Every English term in it must be rendered with exactly its `ko` value, even if confidence is low — consistency across pages matters more than your own preference. Match case-insensitively; plural English forms use the same Korean term. Inside longer names, reuse the Korean of the component terms (e.g. if "Strength" → 근력, then "Hex (Strength)" → "주술 (근력)"). Apply glossary entries only where the English word is used as that game term; ordinary prose uses of words like "force", "common", "reduce", "light", "heavy" are translated naturally.
   On condition pages, in the `[More properties](...)` line translate only the first link text (→ `추가 속성`); the status property names listed after it (e.g. `DisableCombatlog`) are engine identifiers and stay in English.
3. Files to translate (one path per line, relative to the repo root): {BATCH}
   For each `data/en/<path>.md`, write the Korean version to `.cache/ko-staging/<path>.md` (create directories as needed; this staging folder mirrors data/ko). Translate the whole page; do not summarise or skip table rows or list items. Do not modify anything under data/en.
4. Frontmatter: copy it unchanged and add, right after `title_en:`, the two lines
   `title_ko: <Korean title>` and `translation: {status: draft, translator: fable, glossary: {GVER}}`.
5. After writing each file, run `python3 tools/verify.py .cache/ko-staging/<path>.md` from the repo root and fix every FAIL until it passes. Fix WARN lines about untranslated English too, unless the English is a proper name kept on purpose.
6. New terms: for every game term or proper noun you translated that is NOT in the batch glossary, append `English<TAB>Korean<TAB>confidence<TAB>note` (confidence high/medium/low per the guide; note = category tag such as spell, item, condition, feature, class, race, character, location, rule) to {NEWTERMS}. Do not edit data/glossary/terms.tsv.

When finished, reply in at most 4 lines: files written, whether all pass verify.py, number of new terms, and any page you could not complete.
