---
id: abjure-enemy-slow
title_en: 'Abjure Enemy: Slow'
section: conditions
source_url: https://bg3.wiki/wiki/Abjure_Enemy:_Slow
source_revision: 441959
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- No tick type
- No stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions
uids:
- ABJURE_ENEMY_SLOW
- ABJURE_ENEMY
---

# Abjure Enemy: Slow

**Abjure Enemy: Slow**

- The affected creature's [Movement speed](https://bg3.wiki/wiki/Movement_speed) is halved. Taking damage ends this condition.

## Technical details

UID

`ABJURE_ENEMY_SLOW`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `ABJURE_ENEMY`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): start of turn

[Stack priority](https://bg3.wiki/wiki/Stack_priority): 0

[More properties](https://bg3.wiki/wiki/Status_properties): [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Bugs

- Movement speed is not halved. Instead, movement cost is multiplied by 1.5.
- This condition is removed when any action that does not result in a miss is made against the character, rather than when the character receives damage.

## Sources of Abjure Enemy: Slow

- [Abjure Enemy](https://bg3.wiki/wiki/Abjure_Enemy)
