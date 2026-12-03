---
id: rolans-fireball
title_en: Rolan's Fireball
section: spells/level-4
source_url: https://bg3.wiki/wiki/Rolan's_Fireball
source_revision: 422457
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_LOW_Rolan_Fireball
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 7~42': 7d6 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Rolan's Fireball

> For the original spell, see [Fireball](../level-3/fireball.md).

**Rolan's Fireball** is a [level 4 evocation spell](../spells.md). It is a special version of [Fireball](../level-3/fireball.md) only used by [Rolan](../../creatures/rolan.md) if [Lorroakan](../../creatures/lorroakan.md) is defeated and Rolan becomes the master of [Ramazith's Tower](../../locations/ramaziths-tower.md). It allows him to unleash a large explosion at a chosen point within range and causing foes to drop equipped weapons.

## Description

Shoot a bright flame from your fingers that explodes upon contact, torching everything in the vicinity and [Heating](../../conditions/heat-metal-condition.md) metal weapons and armour caught in the flames.

If the creature is only wearing metal armour, it always receives Disadvantage.

If the creature is still touching the metal, you can use a bonus action on subsequent turns to deal another and force the creature to let go or receive Disadvantage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Damage: 7~42**: 7d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_LOW_Rolan_Fireball`

Spell flags

[CanAreaDamageEvade](../technical/canareadamageevade-spell-flag.md), [HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Heat Metal

**[Heat Metal](../../conditions/heat-metal-condition.md)**

Duration: 10 turns

- Heats up a metal weapon or armour on a creature with no save (weapon is automatically prioritized).
- Metal weapons are dropped if the creature holding it fails their initial [Saving Throw](../../core-rules/saving-throws.md).
- If the creature is touching the heated metal item, they receive [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).
- Each subsequent turn, if the creature is still touching the metal, the spellcaster can use [Heat Metal: Reapply Damage](../level-2/heat-metal-reapply-damage.md) to deal another 2d8 [Fire](../../core-rules/damage-types/fire.md) damage, forcing the creature to pass a Saving Throw again or drop the item (if it is a metal weapon).

## Condition: Heat Metal: Disadvantage

**[Heat Metal: Disadvantage](../../conditions/heat-metal-disadvantage.md)**

Duration: 10 turns

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md) until the start of the caster's next Turn.

## How to learn

Used by creatures: [Rolan](../../creatures/rolan.md)

## Notes

- Unlike the [Heat Metal](../level-2/heat-metal.md) spell, Rolan's Fireball does not cause victims to gain the [Weapon Dropped!](../../conditions/weapon-dropped.md) condition and drop their weapons.
