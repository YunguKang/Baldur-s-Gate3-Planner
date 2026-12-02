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

**Hunger of Hadar** is a [level 3 conjuration spell](https://bg3.wiki/wiki/Spells). It creates an area that deals damage and inflicts conditions to creatures in it, including reduced movement speed.

## Description

Creatures within this black sphere are [Blinded](https://bg3.wiki/wiki/Blinded) and take damage at the end of their turn and the start of their turn.

Creatures starting their turn in the area take 2d6 [Cold](https://bg3.wiki/wiki/Cold) damage. Creatures ending their turn in the area possibly take 2d6 [Acid](https://bg3.wiki/wiki/Acid) damage.

The area is [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 3 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 4~24**: 2d6 [Cold](https://bg3.wiki/wiki/Cold)+ 2d6 [Acid](https://bg3.wiki/wiki/Acid) ([Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to negate)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Creates Area: Hunger of Hadar
  - [Concentration](https://bg3.wiki/wiki/Concentration)
  - Duration: 10 turns

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_HungerOfHadar`

Spell flags

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Hunger of Hadar

**[Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar_(area))**Duration: 10 turnsAoE: 6 m (20 ft) Radius A sphere of cold blackness, teeming with unknown horrors. Creatures starting their turn in the area take 2d6 [Cold](https://bg3.wiki/wiki/Cold) damage. Creatures ending their turn in the area possibly take 2d6 [Acid](https://bg3.wiki/wiki/Acid) damage.The area is Difficult Terrain and creatures within are [Blinded](https://bg3.wiki/wiki/Blinded_(condition)). Type: [Summoned](https://bg3.wiki/wiki/Area#Summoned) Condition: Hunger of Hadar (aura) **[Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar_(aura))** • A sphere of cold blackness, teeming with unknown horrors.<br>• Creatures starting their turn in the area take 2d6 [Cold](https://bg3.wiki/wiki/Cold). Creatures ending their turn in the area possibly take 2d6 [Acid](https://bg3.wiki/wiki/Acid).<br>• The area is [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain), and creatures within are [Blinded](https://bg3.wiki/wiki/Blinded).

## How to learn

Classes:

- Class level 5: [Warlock](https://bg3.wiki/wiki/Warlock)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by items:

- [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir) (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))

## Notes

- The spell's cold damage appears to be not dealt by the caster, but the created environment instead. As a result, it does not trigger [Winter's Clutches'](https://bg3.wiki/wiki/Winter%27s_Clutches) [Encrusted with Frost](https://bg3.wiki/wiki/Encrusted_with_Frost) effect.
- The incantation for Hunger of Hadar is **Ira Et Dolor**, Latin for *"Anger and pain"*.

## Bugs

- The spell mistakenly uses a fixed DC 12 Spell Save instead of the caster's, although this only affects the 2d6 [Acid](https://bg3.wiki/wiki/Acid) damage, as the rest of the spell's effects do not require a saving throw.
- When upcast to [Level 4 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots), no sound effect plays when cast upon an enemy.
