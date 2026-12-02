---
id: arcane-echomalefaction
title_en: Arcane Echomalefaction
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Echomalefaction
source_revision: 433512
source_lastmod: '2026-11-28T13:24:39Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Thunder_ReverberationOnStatusApply_Boots_Passive
---

# Arcane Echomalefaction

**Arcane Echomalefaction** is a passive feature which applies Reverberation on enemies after applying a condition.

## Description

When the wearer inflicts a condition upon a hostile creature, they also inflict 2 turns of [Reverberation](../../conditions/reverberation.md).*[See: Bugs]*

## Technical details

UID

`MAG_Thunder_ReverberationOnStatusApply_Boots_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Reverberation

**[Reverberation](../../conditions/reverberation.md)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Strength](../../core-rules/abilities/strength.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](../../core-rules/damage-types/thunder.md)[DRS](../../core-rules/damage-mechanics.md) damage and must succeed a [DC](../../core-rules/dice-rolls.md) 10 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or fall [Prone](../../conditions/prone.md). The condition is removed afterward.

- Creatures [Immune](../../core-rules/damage.md) to [Thunder](../../core-rules/damage-types/thunder.md) damage can't receive Reverberation.

## How to learn

Granted by the equipment:

- [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md)

## Notes

- Arcane Echomalefaction triggers only once for any action or effect which inflicts a condition and affects only one target per trigger. If an action applies a condition to multiple targets simultaneously or sequentially (such as the persistent [Blinded](../../conditions/blinded.md) aura from [Lathander's Light](https://bg3.wiki/wiki/Lathander's_Light_(condition))), the effect triggers only on the first target to receive the condition, even if additional targets become affected later in the turn.
- Applying [Reverberation](../../conditions/reverberation.md) does not trigger this passive.

## Bugs

- Arcane Echomalefaction triggers under many circumstances where it appears it should not, due to hidden technical conditions, such as when a ranged weapon attack misses, when [Sanctuary](../../spells/level-1/sanctuary.md) is cast near enemies, or when revealing an invisible enemy with [See Invisibility](../../spells/level-2/see-invisibility.md).
