---
id: hex
title_en: Hex
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hex
source_revision: 383189
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Bonus actions
- Sources of Necrotic damage
- Bugs
- Recastable spells
uids:
- Target_Hex
properties:
  Cost: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': 1d6 Necrotic (Per attack from caster)
  Details:
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Hex

**Hex** is a [level 1 enchantment spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to curse a creature and deal additional Necrotic damage to them. The curse also imposes Disadvantage on a chosen ability check.

## Description

Make your attacks deal an additional 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage to the target and give it [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on an [Ability](https://bg3.wiki/wiki/Ability_Scores) of your choosing.

If the target dies before the spell ends, you can [Reapply Hex](https://bg3.wiki/wiki/Reapply_Hex) to a new creature without expending a [Spell Slot](https://bg3.wiki/wiki/Spells#Spell_Slots).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Level 1 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 1~6**: 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) (Per attack from caster)
- **Details**
  - Range: 18 m (60 ft)
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Hex`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Hex (Strength)](https://bg3.wiki/wiki/Hex_(Strength))
- [Hex (Dexterity)](https://bg3.wiki/wiki/Hex_(Dexterity))
- [Hex (Constitution)](https://bg3.wiki/wiki/Hex_(Constitution))
- [Hex (Intelligence)](https://bg3.wiki/wiki/Hex_(Intelligence))
- [Hex (Wisdom)](https://bg3.wiki/wiki/Hex_(Wisdom))
- [Hex (Charisma)](https://bg3.wiki/wiki/Hex_(Charisma))

## Condition: Reapply Hex

**[Reapply Hex](https://bg3.wiki/wiki/Reapply_Hex_(condition))**

- Can cast Hex without expending a new [spell slot](https://bg3.wiki/wiki/Spell_Slot).

## How to learn

Classes:

- Class level 1: [Warlock](https://bg3.wiki/wiki/Warlock)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by feats: [Magic Initiate: Warlock](https://bg3.wiki/wiki/Magic_Initiate:_Warlock)

## Notes

- "Disadvantage on an Ability of your choosing" only applies to chosen [*Checks*](https://bg3.wiki/wiki/Dice_rolls#Ability_checks), not *all rolls* utilising that [Ability](https://bg3.wiki/wiki/Abilities): the target still rolls normally on [Saving Throws](https://bg3.wiki/wiki/Saving_Throws) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls).
- If the target dies or is knocked out before spell's duration ends, gain [Reapply Hex](https://bg3.wiki/wiki/Reapply_Hex). While in this state, a glowing shattered crystal appears above the caster's head.
- Hex damage can be applied multiple times to apply with multiple successful [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll), *as long as the attack is made by the originating warlock caster*. Example scenarios:
  - A Warlock hits the target with a melee or ranged weapon attack: additional 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic).
  - A Level 1 Warlock casts [Eldritch Blast](https://bg3.wiki/wiki/Eldritch_Blast) and hits the target: additional 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic).
  - A Level 5 Warlock casts [Eldritch Blast](https://bg3.wiki/wiki/Eldritch_Blast) and hits the target with *both* rays: additional 2d6 [Necrotic](https://bg3.wiki/wiki/Necrotic), for hitting twice.
  - A Level 3 Warlock casts [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray) and hits the target with *all three rays*: additional 3d6 [Necrotic](https://bg3.wiki/wiki/Necrotic), for hitting three times.
  - A Level 5 Warlock casts [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray) and hits the target with *all four rays*: additional 4d6 [Necrotic](https://bg3.wiki/wiki/Necrotic), for hitting four times.
- Hex is only triggered by hitting the target with a successful [Attack Roll](https://bg3.wiki/wiki/Attack_Roll), and not by other sources of damage. Example scenarios:
  - A Warlock casts [Magic Missile](https://bg3.wiki/wiki/Magic_Missile) (which does not require an Attack Roll): no additional damage from Hex.
  - A Warlock casts [Fireball](https://bg3.wiki/wiki/Fireball) (which requires a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), not an Attack Roll): no additional damage from Hex.
- Unlike the tabletop version, this spell lasts until the caster's concentration is broken.
- Hex has two incantations: **Te Exsecro**, Latin for *"I curse you"*, and **Maledictus**, Latin for *"speak ill of / abuse"*.

## Bugs

- If a creature has Hex applied, and lands a Critical Hit against the caster that triggers any "on hit / damage" abilities to damage the hexed creature, the damage of Hex is doubled along with the regular damage.
  - For example, a Goblin Warlock casts [Armour of Agathys](https://bg3.wiki/wiki/Armour_of_Agathys) on themselves, and then Hex on Lae'zel. Lae'zel then lands a Critical Hit on the Goblin Warlock, taking 5 [Cold](https://bg3.wiki/wiki/Cold) damage from **Armour of Agathys** in the process. This triggers **Hex** to deal an additional 1d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) to Lae'zel, which is then (erroneously) doubled to 2d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) due to the Critical Hit.
