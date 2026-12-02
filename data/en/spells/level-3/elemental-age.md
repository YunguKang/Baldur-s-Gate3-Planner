---
id: elemental-age
title_en: Elemental Age
section: spells/level-3
source_url: https://bg3.wiki/wiki/Elemental_Age
source_revision: 426003
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Bonus actions
- Bugs
uids:
- Shout_MAG_Self_ElementalWeapon
properties:
  Cost: Bonus Action
  Details: 'Range: Self'
---

# Elemental Age

**Elemental Age** is a [level 3 transmutation spell](../spells.md). It enhances the caster's main hand weapon with a chosen element, increasing its damage and accuracy.

## Description

Give your main hand weapon a +1 bonus to its [Attack Rolls](../../core-rules/attacks.md) and an additional 1d4 [Acid](../../core-rules/damage-types/acid.md), [Cold](../../core-rules/damage-types/cold.md) or [Fire](../../core-rules/damage-types/fire.md) damage to its strikes depending on the elemental age embodied.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**: Range: Self

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_Self_ElementalWeapon`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Corrosive Age](https://bg3.wiki/wiki/Corrosive_Age)
- [Glacial Age](https://bg3.wiki/wiki/Glacial_Age)
- [Burning Age](https://bg3.wiki/wiki/Burning_Age)

## How to learn

Granted by items:

- [Flail of Ages](../../equipment/weapons/flail-of-ages.md) (Recharge: [Long rest](../../core-rules/resting.md))

## Notes

- This spell can be used to enchant a different melee weapon as follows:
  - Equipping the weapon to be enchanted to the main-hand and the flail to the off-hand of a party member with the [Dual Wielder](../../features/passive/dual-wielder.md) [Feat](../../feats/feats.md).
  - Casting the spell to enchant the main-hand melee weapon; the enchanted weapon remains enchanted regardless if transferred to another party member or if the flail is unequipped or transferred to another party member.
- This spell does not stack with [Draconic Elemental Weapon](draconic-elemental-weapon.md), [Elemental Weapon](elemental-weapon.md), or another variant of Elemental Age.
- It does stack with [Magic Weapon](../level-2/magic-weapon.md) and [Elemental Cleaver](../../features/actions/elemental-cleaver.md).

## Bugs

- Casting Elemental Age while standing on top of weapons that are on the ground will enchant both the Flail of Ages and the weapons at the same time.
- The description states that "The blade can be unequipped and equipped again, but has to stay on the spellcaster's person." but this is simply text inherited from the parent spell `Shout_FlameBlade` and does not apply here.
- The extra damage is not applied if the weapon is thrown.
