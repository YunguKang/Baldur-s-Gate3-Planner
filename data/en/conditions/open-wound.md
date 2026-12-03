---
id: open-wound
title_en: Open Wound
section: conditions
source_url: https://bg3.wiki/wiki/Open_Wound
source_revision: 447541
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status properties
- Conditions
- Constitution saving throws
uids:
- HAG_SMALLCUT
- HAG_SMALLCUT
---

# Open Wound

> Not to be confused with [Open Wounds](../features/actions/open-wounds.md) and [Gaping Wounds (condition)](https://bg3.wiki/wiki/Gaping_Wounds_(condition))

**Open Wound**

- Creature has recently cut itself.
- Will lead into the [Rotting](rotting.md) condition if a [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) fails.
- Removed by healing.

## Technical details

UID

`HAG_SMALLCUT`

[Stack ID](../core-rules/conditions.md): `HAG_SMALLCUT`

[More properties](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## Condition: Rotting

**[Rotting](rotting.md)**

Duration: 25 turns

[CON](../core-rules/abilities/constitution.md) [Save](../core-rules/saving-throws.md) ([DC](../core-rules/dice-rolls.md) 15)

- Open wound is starting to rot.
- [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using Charisma.
- [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) to remove condition when the condition expires from duration. Failure will lead to you gaining [Flesh Rot](flesh-rot.md).

## Sources of Open Wound

- Barbed Bulrush – interacting with the plant inflicts this condition on a failed DC 10 [Sleight of Hand](../core-rules/skills/sleight-of-hand.md) [Check](../core-rules/abilities.md)
- Spike Traps – triggering a trap inflicts this condition and [Bleeding](bleeding.md) with no [Saving Throw](../core-rules/saving-throws.md).

## Notes

- The in-game tooltip does not mention it, but this condition can be removed by healing the afflicted target.
