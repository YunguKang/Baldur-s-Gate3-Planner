---
id: confused
title_en: Confused
section: conditions
source_url: https://bg3.wiki/wiki/Confused
source_revision: 446398
source_lastmod: '2026-11-28T13:54:22Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- CONFUSION
- MADNESS
---

# Confused

**Confused**

- Affected entity is [hostile](../core-rules/hostile.md) to everyone, wanders around aimlessly, and occasionally skips turns in its stupor

## Technical details

UID

`CONFUSION`

[Stack ID](../core-rules/conditions.md): `MADNESS`

[Status groups](../core-rules/status-groups.md): [SG_Confused](technical/sg-confused.md)

[Stack priority](../core-rules/conditions.md): 2

[More properties](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Confused

- [Infectious Madness](../features/passive/infectious-madness.md)
- [Scar of Mirages](../features/passive/scar-of-mirages.md)
- [Animus Screech](../features/actions/animus-screech.md)
- [Confusion](../spells/level-4/confusion.md)
- [Disconcerting Visage](../spells/level-5/disconcerting-visage.md)
- [Disconcerting Visage (Tactician)](../spells/level-5/disconcerting-visage-tactician.md)
- [Mind Screech](../features/actions/mind-screech.md)
- [Rolan's Colour Spray](../spells/level-1/rolans-colour-spray.md)
- [Wail of Loss (Assistant)](../spells/level-4/wail-of-loss-assistant.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `MADNESS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Confused | • Affected entity is [hostile](../core-rules/hostile.md) to everyone, wanders around aimlessly, and occasionally skips turns in its stupor |
| [Insanity's Kiss](insanitys-kiss-condition.md) | • [Hostile](../core-rules/hostile.md) to all other creatures for the condition's duration. |
| [Madness](madness.md) | • [Hostile](../core-rules/hostile.md) to everyone in the vicinity. |
