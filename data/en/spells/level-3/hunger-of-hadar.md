---
id: hunger-of-hadar
title_en: Hunger of Hadar
section: spells/level-3
source_url: https://bg3.wiki/wiki/Hunger_of_Hadar
source_revision: 414550
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Dexterity saving throws
- Actions
- Sources of Cold damage
- Sources of Acid damage
- Bugs
uids:
- Target_HungerOfHadar
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 4~24': 2d6 Cold + 2d6 Acid (Dexterity Saving Throw to negate)
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Hunger of Hadar'
  - Concentration
  - 'Duration: 10 turns'
---

# Hunger of Hadar

**Hunger of Hadar** is a [level 3 conjuration spell](../spells.md). It creates an area that deals damage and inflicts conditions to creatures in it, including reduced movement speed.

## Description

Creatures within this black sphere are [Blinded](../../conditions/blinded.md) and take damage at the end of their turn and the start of their turn.

Creatures starting their turn in the area take 2d6 [Cold](../../core-rules/damage-types/cold.md) damage. Creatures ending their turn in the area possibly take 2d6 [Acid](../../core-rules/damage-types/acid.md) damage.

The area is [Difficult Terrain](../../conditions/difficult-terrain.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Damage: 4~24**: 2d6 [Cold](../../core-rules/damage-types/cold.md)+ 2d6 [Acid](../../core-rules/damage-types/acid.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to negate)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Creates Area: Hunger of Hadar
  - [Concentration](../../core-rules/concentration.md)
  - Duration: 10 turns

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_HungerOfHadar`

Spell flags

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Hunger of Hadar

**[Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar_(area))**Duration: 10 turnsAoE: 6 m (20 ft) Radius A sphere of cold blackness, teeming with unknown horrors. Creatures starting their turn in the area take 2d6 [Cold](../../core-rules/damage-types/cold.md) damage. Creatures ending their turn in the area possibly take 2d6 [Acid](../../core-rules/damage-types/acid.md) damage.The area is Difficult Terrain and creatures within are [Blinded](../../conditions/blinded.md). Type: [Summoned](../../core-rules/areas.md) Condition: Hunger of Hadar (aura) **[Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar_(aura))** • A sphere of cold blackness, teeming with unknown horrors.<br>• Creatures starting their turn in the area take 2d6 [Cold](../../core-rules/damage-types/cold.md). Creatures ending their turn in the area possibly take 2d6 [Acid](../../core-rules/damage-types/acid.md).<br>• The area is [Difficult Terrain](../../conditions/difficult-terrain.md), and creatures within are [Blinded](../../conditions/blinded.md).

## How to learn

Classes:

- Class level 5: [Warlock](../../classes/warlock.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md) (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- The spell's cold damage appears to be not dealt by the caster, but the created environment instead. As a result, it does not trigger [Winter's Clutches'](https://bg3.wiki/wiki/Winter's_Clutches) [Encrusted with Frost](../../conditions/encrusted-with-frost.md) effect.
- The incantation for Hunger of Hadar is **Ira Et Dolor**, Latin for *"Anger and pain"*.

## Bugs

- The spell mistakenly uses a fixed DC 12 Spell Save instead of the caster's, although this only affects the 2d6 [Acid](../../core-rules/damage-types/acid.md) damage, as the rest of the spell's effects do not require a saving throw.
- When upcast to [Level 4 Spell Slot](../spells.md), no sound effect plays when cast upon an enemy.
