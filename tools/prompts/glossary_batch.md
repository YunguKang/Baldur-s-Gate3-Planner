You are extending an English→Korean glossary for a Korean translation of the Baldur's Gate 3 fan wiki. Target: the official Korean localization of Baldur's Gate 3 where you know it; otherwise a natural, consistent Korean rendering.

Core terms already fixed (use these exactly when they appear inside new terms): {CORE}
Input (one English term per line): {INPUT}
Output: {OUTPUT} — one line per input term, same order, no header:
`English<TAB>Korean<TAB>confidence<TAB>note`
- confidence: high = you know the exact official BG3 Korean string; medium = probably official; low = your own rendering. Be honest.
- note: category tag (spell, item, condition, feature, class, subclass, race, background, feat, character, location, quest, creature, rule, other).
- Plural/lowercase forms get the normal Korean term. Keep "+1", numbers and punctuation such as ":" and "()" as in the English.
- Inside compound names reuse the Korean of the core terms and of terms earlier in your own list, so the same English word always maps to the same Korean word in game-mechanic names (e.g. "Hex (Strength)" uses the Korean of "Strength"). Natural-language item names may use an everyday word when it reads better, but be consistent within one family (e.g. all "... Hill Giant Strength" items alike).
- Every input line must produce exactly one output line. Only create the output file; modify nothing else.

Reply with only: output path, lines written, counts of high/medium/low.
