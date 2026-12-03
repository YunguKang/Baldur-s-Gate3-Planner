---
id: spiritual-weapon-maul
title_en: 'Spiritual Weapon: Maul'
section: spells/level-2
source_url: https://bg3.wiki/wiki/Spiritual_Weapon:_Maul
source_revision: 423476
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Bonus actions
- Sources of Force damage
- Summoning actions
uids:
- Target_SpiritualWeapon_Maul
properties:
  Cost: Bonus Action + Level 2 Spell Slot
  'Damage: 2~9 + modifiers': 1d8 + 1 + Spellcasting modifier Force
  Details: 'Range: 18 m (60 ft)'
---

# Spiritual Weapon: Maul

> This article is about the spell. For the summoned weapon, see [Spiritual Weapon (maul)](../../creatures/spiritual-weapon-maul.md). For other uses, see [Spiritual Weapon (disambiguation)](../../disambiguation/spiritual-weapon-disambiguation.md).

**Spiritual Weapon: Maul** is a [level 2 evocation spell](../spells.md). This spell is a variant of the Level 2 Evocation Spell, [Spiritual Weapon](spiritual-weapon.md). It allows spellcasters to summon a floating Maul that can attack enemies.

## Description

Create a floating, spectral maul.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](../spells.md) [Force](../../core-rules/damage-types/force.md)
- **Details**: Range: 18 m (60 ft)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): For every 2 spell slot levels higher than 2nd, the weapon gains 8 [hit points](../../core-rules/hit-points.md) and deals an additional 1d8 [Force](../../core-rules/damage-types/force.md) damage.

## Technical details

UID

`Target_SpiritualWeapon_Maul`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Creature: Spiritual Weapon (maul)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **10** | [INT](../../core-rules/abilities/intelligence.md) **10** | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns | 10 turns | 10 turns |
| Hit Points | Hit Points | Hit Points | 20 | 20 | 20 |
| Armour Class | Armour Class | Armour Class | 10 | 10 | 10 |
| Movement Speed | Movement Speed | Movement Speed | 6 m (20 ft) | 6 m (20 ft) | 6 m (20 ft) |
| Size | Size | Size | Tiny | Tiny | Tiny |

- **[Maul Blow](../../features/actions/maul-blow.md) (Bonus Action)**: Smash into a target with your mighty head.

- **[Concussive Smash](../../features/actions/concussive-smash-spiritual-weapon.md) (Bonus Action)**: Possibly [Daze](../../conditions/dazed.md) your target. They can't take reactions and lose the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Fly](../../features/actions/fly-spiritual-weapon.md) (Movement Speed)**: Fly to a target position

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](../../features/actions/help.md) this creature.

## How to learn

This spell is a variation of:<br>[Spiritual Weapon](spiritual-weapon.md)
