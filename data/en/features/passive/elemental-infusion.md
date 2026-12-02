---
id: elemental-infusion
title_en: Elemental Infusion
section: features/passive
source_url: https://bg3.wiki/wiki/Elemental_Infusion
source_revision: 432497
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_ElementalGish_ElementalInfusion_Ring_Passive
---

# Elemental Infusion

**Elemental Infusion** is a passive feature that adds elemental damage to the wearer's next weapon attack, after dealing elemental damage with a spell.

## Description

When you deal [Acid](../../core-rules/damage-types/acid.md), [Cold](../../core-rules/damage-types/cold.md), [Fire](../../core-rules/damage-types/fire.md), [Lightning](../../core-rules/damage-types/lightning.md), or [Thunder](../../core-rules/damage-types/thunder.md) damage using a [Spell](../../spells/spells.md) or a [Cantrip](../../spells/lists/list-of-cantrips.md), that element infuses your weapon.

Until the end of your next turn, you deal an additional **1d4** damage of that element on your first successful weapon attack.

## Technical details

UID

`MAG_ElementalGish_ElementalInfusion_Ring_Passive`

Stats functor context: `OnDamage`

## How to learn

Granted by the equipment:

- [Ring of Elemental Infusion](../../equipment/rings/ring-of-elemental-infusion.md)

Used by creatures:

- [Umr'a'ac](https://bg3.wiki/wiki/Umr'a'ac)

## Notes

- Elemental Infusion can apply its damage bonus [multiple times](../../core-rules/damage-mechanics.md) to a single weapon attack.
- The individual elemental damage boost conditions all share the same `StackID` with each other, meaning only one may be active on a character at a time. However, the conditions also use a `StackType` of `Overwrite`, meaning the last condition applied from the passive is the condition that will actually affect the wearer's next weapon attack. Due to the way the passive is written, this causes a priority effect where the conditions follow this order of priority (with the later conditions overwriting the earlier conditions):
  - [Acid Infusion](https://bg3.wiki/wiki/Acid_Infusion) < [Cold Infusion](https://bg3.wiki/wiki/Cold_Infusion) < [Fire Infusion](https://bg3.wiki/wiki/Fire_Infusion) < [Lightning Infusion](https://bg3.wiki/wiki/Lightning_Infusion) < [Thunder Infusion](https://bg3.wiki/wiki/Thunder_Infusion)
    - This means that if a character attacks an enemy with a spell that deals primarily Fire damage, but is also dealing bonus Thunder damage, the character will be left with Thunder Infusion.

## Condition: Acid Infusion

**[Acid Infusion](https://bg3.wiki/wiki/Acid_Infusion)**

Duration: 2 turns

- The affected entity deals an additional 1d4 [Acid](../../core-rules/damage-types/acid.md) the next time it deals damage with a weapon.

## Condition: Cold Infusion

**[Cold Infusion](https://bg3.wiki/wiki/Cold_Infusion)**

Duration: 2 turns

- The affected entity deals an additional 1d4 [Cold](../../core-rules/damage-types/cold.md) the next time it deals damage with a weapon.

## Condition: Fire Infusion

**[Fire Infusion](https://bg3.wiki/wiki/Fire_Infusion)**

Duration: 2 turns

- The affected entity deals an additional 1d4 [Fire](../../core-rules/damage-types/fire.md) the next time it deals damage with a weapon.

## Condition: Lightning Infusion

**[Lightning Infusion](https://bg3.wiki/wiki/Lightning_Infusion)**

Duration: 2 turns

- The affected entity deals an additional 1d4 [Lightning](../../core-rules/damage-types/lightning.md) the next time it deals damage with a weapon.

## Condition: Thunder Infusion

**[Thunder Infusion](https://bg3.wiki/wiki/Thunder_Infusion)**

Duration: 2 turns

- The affected entity deals an additional 1d4 [Thunder](../../core-rules/damage-types/thunder.md) the next time it deals damage with a weapon.
