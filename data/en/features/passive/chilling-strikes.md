---
id: chilling-strikes
title_en: Chilling Strikes
section: features/passive
source_url: https://bg3.wiki/wiki/Chilling_Strikes
source_revision: 438455
source_lastmod: '2026-11-28T13:26:46Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- END_ChillTouch_OnAttack
---

# Chilling Strikes

> Not to be confused with [Chilling Strike](chilling-strike.md)

**Chilling Strikes** is a passive feature that inflicts [Bone Chill](https://bg3.wiki/wiki/Bone_Chilled_(condition)) on targets you attack.

## Description

Your strikes [Bone Chill](https://bg3.wiki/wiki/Bone_Chilled_(condition)) your target. They cannot regain hit points and if they are undead they have disadvantage on attack rolls.

## Technical details

UID

`END_ChillTouch_OnAttack`

Property flags: Highlighted

Stats functor context: `OnAttack`

## Condition: Bone Chilled

**[Bone Chilled](../../conditions/bone-chilled.md)**

Duration: 2 turns

- Can not regain [hit points](../../core-rules/hit-points.md).
- Cannot help [Downed](../../conditions/downed.md) characters.
- If Undead, has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures:

- [Blasphemous Acolyte](../../creatures/blasphemous-acolyte.md)
