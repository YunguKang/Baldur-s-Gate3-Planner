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

**Hex** is a [level 1 enchantment spell](../spells.md). It allows spellcasters to curse a creature and deal additional Necrotic damage to them. The curse also imposes Disadvantage on a chosen ability check.

## Description

Make your attacks deal an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage to the target and give it [Disadvantage](../../core-rules/advantage.md) on an [Ability](../../core-rules/abilities.md) of your choosing.

If the target dies before the spell ends, you can [Reapply Hex](https://bg3.wiki/wiki/Reapply_Hex) to a new creature without expending a [Spell Slot](../spells.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 1~6**: 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) (Per attack from caster)
- **Details**
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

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

- Can cast Hex without expending a new [spell slot](../spells.md).

## How to learn

Classes:

- Class level 1: [Warlock](../../classes/warlock.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by feats: [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md)

## Notes

- "Disadvantage on an Ability of your choosing" only applies to chosen [*Checks*](../../core-rules/dice-rolls.md), not *all rolls* utilising that [Ability](../../core-rules/abilities.md): the target still rolls normally on [Saving Throws](../../core-rules/saving-throws.md) and [Attack Rolls](../../core-rules/attacks.md).
- If the target dies or is knocked out before spell's duration ends, gain [Reapply Hex](https://bg3.wiki/wiki/Reapply_Hex). While in this state, a glowing shattered crystal appears above the caster's head.
- Hex damage can be applied multiple times to apply with multiple successful [Attack Rolls](../../core-rules/attacks.md), *as long as the attack is made by the originating warlock caster*. Example scenarios:
  - A Warlock hits the target with a melee or ranged weapon attack: additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md).
  - A Level 1 Warlock casts [Eldritch Blast](../level-0/eldritch-blast.md) and hits the target: additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md).
  - A Level 5 Warlock casts [Eldritch Blast](../level-0/eldritch-blast.md) and hits the target with *both* rays: additional 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md), for hitting twice.
  - A Level 3 Warlock casts [Scorching Ray](../level-2/scorching-ray.md) and hits the target with *all three rays*: additional 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md), for hitting three times.
  - A Level 5 Warlock casts [Scorching Ray](../level-2/scorching-ray.md) and hits the target with *all four rays*: additional 4d6 [Necrotic](../../core-rules/damage-types/necrotic.md), for hitting four times.
- Hex is only triggered by hitting the target with a successful [Attack Roll](../../core-rules/attacks.md), and not by other sources of damage. Example scenarios:
  - A Warlock casts [Magic Missile](magic-missile.md) (which does not require an Attack Roll): no additional damage from Hex.
  - A Warlock casts [Fireball](../level-3/fireball.md) (which requires a [Saving Throw](../../core-rules/saving-throws.md), not an Attack Roll): no additional damage from Hex.
- Unlike the tabletop version, this spell lasts until the caster's concentration is broken.
- Hex has two incantations: **Te Exsecro**, Latin for *"I curse you"*, and **Maledictus**, Latin for *"speak ill of / abuse"*.

## Bugs

- If a creature has Hex applied, and lands a Critical Hit against the caster that triggers any "on hit / damage" abilities to damage the hexed creature, the damage of Hex is doubled along with the regular damage.
  - For example, a Goblin Warlock casts [Armour of Agathys](armour-of-agathys.md) on themselves, and then Hex on Lae'zel. Lae'zel then lands a Critical Hit on the Goblin Warlock, taking 5 [Cold](../../core-rules/damage-types/cold.md) damage from **Armour of Agathys** in the process. This triggers **Hex** to deal an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) to Lae'zel, which is then (erroneously) doubled to 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md) due to the Critical Hit.
