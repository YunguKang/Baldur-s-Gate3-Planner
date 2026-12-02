---
id: produce-flame
title_en: Produce Flame
section: spells/level-0
source_url: https://bg3.wiki/wiki/Produce_Flame
source_revision: 387994
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Cantrips
- Conjuration spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Fire damage
- Bugs
- Light Emitting
uids:
- Shout_ProduceFlame
properties:
  Cost: Action
  'Damage: 1~8': 1d8 Fire
  Details: 'Range: Self'
---

# Produce Flame

**Produce Flame** is a [cantrip (Conjuration)](../spells.md). It creates a blue flame in the caster's palm which emanates light and can be [thrown](../../features/actions/throw.md) at enemies.

## Description

A flame in your hand sheds a light in a 9 m (30 ft) radius and deals 1d8 [Fire](../../core-rules/damage-types/fire.md) damage when thrown.

Throwing the flame immediately after you conjure it does not cost an [Action](../../core-rules/resources.md). Extinguishing or throwing it on subsequent turns costs an action. The throw has a range of 9 m (30 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: 1d8 [Fire](../../core-rules/damage-types/fire.md)
- **Details**: Range: Self

## At higher levels

- At [character level](../../core-rules/character-level.md) 5, the damage of the hurled flame increases to 2d8 [Fire](../../core-rules/damage-types/fire.md).
- At character level 10, the damage of the hurled flame increases to 3d8 [Fire](../../core-rules/damage-types/fire.md).

## Technical details

UID

`Shout_ProduceFlame`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Grants:

- [Produce Flame: Hurl](https://bg3.wiki/wiki/Produce_Flame:_Hurl)
- [Produce Flame: Dismiss](https://bg3.wiki/wiki/Produce_Flame:_Dismiss)

## Condition: Produce Flame

**[Produce Flame](https://bg3.wiki/wiki/Produce_Flame_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- A flickering flame sheds light in a 9 m (30 ft) radius around the creature.

## How to learn

Classes:

- Class level 1: [Cleric](../../classes/cleric.md) and [Druid](../../classes/druid.md)

Races:

- Character level 1: [Asmodeus Tiefling](../../races/tiefling.md)

(*Character level* is the sum of all class levels for a multi-classed character.)

Granted by feats: [Magic Initiate: Cleric](../../features/passive/magic-initiate-cleric.md) and [Magic Initiate: Druid](../../features/passive/magic-initiate-druid.md)

Granted by items:

- [Moon Devotion Robe](../../equipment/armour/moon-devotion-robe.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- Objects such as torches, campfires, and braziers ignite when taking fire damage; this spell provides an easy way to ignite them from a distance.
- On console, if you did not enter combat with the flame in hand, you can use the Hurl action by casting the spell from the radial menu, then selecting the spell a second time, bringing up a submenu, and selecting Hurl. If you were holding a flame at the start of combat, you may have to create a radial menu option to Hurl the flame. Highlight the radial space you would like to use, then consult the bottom right for the contextual button to "Set Slot".
- Produce Flame has two incantations: *"Fiat Lux"*, Latin for "let there be light", and *"Sol Invictus"*, Latin for "unconquered sun".

## Bugs

- The damage on the tooltip for Produce Flame is not marked correctly for the increases at level 5 and 10. The tooltip for the throwing action, [Produce Flame: Hurl](https://bg3.wiki/wiki/Produce_Flame:_Hurl), is marked correctly, and the damage scales correctly.
- The version of this Cantrip granted to [Asmodeus tieflings](../../races/tiefling.md) uses the character's Wisdom modifier to hurl the flame, rather than Charisma as stated in the [Produce Flame: Hurl](https://bg3.wiki/wiki/Produce_Flame:_Hurl) tooltip.
