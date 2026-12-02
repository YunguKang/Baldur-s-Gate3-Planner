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

When the wearer inflicts a condition upon a hostile creature, they also inflict 2 turns of [Reverberation](https://bg3.wiki/wiki/Reverberation).*[See: Bugs]*

## Technical details

UID

`MAG_Thunder_ReverberationOnStatusApply_Boots_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Reverberation

**[Reverberation](https://bg3.wiki/wiki/Reverberation)**

Duration: 2 turns

- Affected entity has a -1 penalty to [Strength](https://bg3.wiki/wiki/Strength), [Dexterity](https://bg3.wiki/wiki/Dexterity), and [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](https://bg3.wiki/wiki/Thunder)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage and must succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 10 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or fall [Prone](https://bg3.wiki/wiki/Prone). The condition is removed afterward.

- Creatures [Immune](https://bg3.wiki/wiki/Damage_Types#Immunity) to [Thunder](https://bg3.wiki/wiki/Thunder) damage can't receive Reverberation.

## How to learn

Granted by the equipment:

- [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour)

## Notes

- Arcane Echomalefaction triggers only once for any action or effect which inflicts a condition and affects only one target per trigger. If an action applies a condition to multiple targets simultaneously or sequentially (such as the persistent [Blinded](https://bg3.wiki/wiki/Blinded) aura from [Lathander's Light](https://bg3.wiki/wiki/Lathander%27s_Light_(condition))), the effect triggers only on the first target to receive the condition, even if additional targets become affected later in the turn.
- Applying [Reverberation](https://bg3.wiki/wiki/Reverberation) does not trigger this passive.

## Bugs

- Arcane Echomalefaction triggers under many circumstances where it appears it should not, due to hidden technical conditions, such as when a ranged weapon attack misses, when [Sanctuary](https://bg3.wiki/wiki/Sanctuary) is cast near enemies, or when revealing an invisible enemy with [See Invisibility](https://bg3.wiki/wiki/See_Invisibility).
