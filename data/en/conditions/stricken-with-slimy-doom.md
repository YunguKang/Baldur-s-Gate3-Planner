---
id: stricken-with-slimy-doom
title_en: Stricken With Slimy Doom
section: conditions
source_url: https://bg3.wiki/wiki/Stricken_With_Slimy_Doom
source_revision: 447947
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Bugs
- Conditions
uids:
- CONTAGION_SLIMY_DOOM
- CONTAGION_SLIMY_DOOM
---

# Stricken With Slimy Doom

**Stricken With Slimy Doom**

- Affected entity oozes waxy, globulous blood. It has [Disadvantage](../core-rules/advantage.md) on [Constitution](../core-rules/abilities/constitution.md) [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).
- In addition, whenever it takes damage, it is [Stunned](stunned.md) until the end of its next turn.

[Diseased](technical/diseased-status-group.md)

## Technical details

UID

`CONTAGION_SLIMY_DOOM`

[Stack ID](../core-rules/conditions.md): `CONTAGION_SLIMY_DOOM`

[Status groups](../core-rules/status-groups.md): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[Loses duration](../core-rules/conditions.md): start of turn

## Passive: Slimy Doom: Stunned

[Slimy Doom: Stunned](../features/passive/slimy-doom-stunned.md)

When the affected entity is hit with an attack, it becomes [Stunned](stunned.md) for 1 turn.

## Bugs

- A creature will not be stunned if it has another passive feature which also triggers on taking damage (more precisely, any passive with an `OnDamaged` `StatsFunctorContext`). An example is [Gortash](../creatures/enver-gortash.md) with [Invoke the Black Hand](../features/actions/invoke-the-black-hand.md).

## Sources of Stricken With Slimy Doom

- [Contagion Poisoned: Stage 3](contagion-poisoned-stage-3-slimy-doom.md)
