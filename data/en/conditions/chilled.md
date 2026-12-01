---
id: chilled
title_en: Chilled
section: conditions
source_url: https://bg3.wiki/wiki/Chilled
source_revision: 446352
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Vulnerable to Bludgeoning
- Vulnerable to Thunder
- Vulnerable to Force
- Resistant to all Fire
- Has status groups
- Has status properties
- Conditions
uids:
- CHILLED
- CHILLED
---

# Chilled

**Chilled**

- Affected entity is [vulnerable](https://bg3.wiki/wiki/Vulnerable) to [Cold](../unsorted/cold.md) damage and [resistant](https://bg3.wiki/wiki/Resistant) to [Fire](../unsorted/fire.md) damage.
- Applying [Wet](wet.md) to a chilled entity will make it [Frozen](https://bg3.wiki/wiki/Frozen) for Duration: 1 turn.

## Technical details

UID

`CHILLED`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `CHILLED`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Surface](https://bg3.wiki/wiki/SG_Surface)

[More properties](https://bg3.wiki/wiki/Status_properties): [DisableCombatlog](https://bg3.wiki/wiki/Status_properties/DisableCombatlog), [DisableOverhead](https://bg3.wiki/wiki/Status_properties/DisableOverhead), [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Condition: Frozen

**[Frozen](https://bg3.wiki/wiki/Frozen)**

Duration: 1 turn

- Affected entity is utterly enamelled in ice and is [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group)). If it is dealt Bludgeoning, Thunder, or Force damage, the ice shatters, ending the condition.
- Gains [Vulnerability](https://bg3.wiki/wiki/Vulnerability) to [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Thunder](https://bg3.wiki/wiki/Thunder), and [Force](https://bg3.wiki/wiki/Force) damage.
- Gains [Resistance](https://bg3.wiki/wiki/Resistance) to [Fire](../unsorted/fire.md) damage.
- Gains immunity to [Burning](burning.md) and [Encrusted with Frost](encrusted-with-frost.md).

## Notes

- The order of application of conditions matters. Chilling an already wet target will not freeze it. It must be chilled and then wet. However, applying wet to an already wet and chilled target will freeze it.
- The duration of the [Frozen](https://bg3.wiki/wiki/Frozen) condition ticks down at the start of the affected creature's turn. With a duration of just 1 turn, this means the effect will *immediately* end at the start of the frozen creature's turn without disabling it for even a single turn.
  - When applied with [Encrusted with Frost](encrusted-with-frost.md), [Frozen](https://bg3.wiki/wiki/Frozen) will instead last 2 turns (so effectively 1 full round), so it does not have this issue.

## Sources of Chilled

- [Chilling Counter](https://bg3.wiki/wiki/Chilling_Counter)
- [Elements of an Epoch](https://bg3.wiki/wiki/Elements_of_an_Epoch)
- [Insidious Cold](https://bg3.wiki/wiki/Insidious_Cold)
- [Cold Embrace](https://bg3.wiki/wiki/Cold_Embrace)
- [Icy Regurgitation](https://bg3.wiki/wiki/Icy_Regurgitation)
- [Slam (Water Elemental)](https://bg3.wiki/wiki/Slam_(Water_Elemental))
- [Hiemal Strike](https://bg3.wiki/wiki/Hiemal_Strike)
