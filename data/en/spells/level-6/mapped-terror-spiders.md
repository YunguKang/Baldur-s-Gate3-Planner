---
id: mapped-terror-spiders
title_en: 'Mapped Terror: Spiders'
section: spells/level-6
source_url: https://bg3.wiki/wiki/Mapped_Terror:_Spiders
source_revision: 420807
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Illusion spells
- Wisdom saving throws
- Actions
uids:
- Target_LOW_HouseOfGrief_ExploitFear_Spider_2
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per combat'
---

# Mapped Terror: Spiders

> For other versions of Mapped Terror, see [Mapped Terror (disambiguation)](https://bg3.wiki/wiki/Mapped_Terror_(disambiguation)).

**Mapped Terror: Spiders** is a [level 6 illusion spell](../spells.md). This spell terrifies its target by transforming [Viconia DeVir](../../creatures/viconia-devir.md) and two of her allies into vicious spiders. It cannot be learned by party members.

## Description

Exploit one of the target's deepest fears by transforming your followers into spiders.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - Recharge: Per combat

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_HouseOfGrief_ExploitFear_Spider_2`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## Condition: Heartform Terror: Spider

**[Heartform Terror: Spider](../../conditions/heartform-terror-spider-condition.md)**

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- This creature has twisted its form into one of your fears.

### Creature: Sharran Spider

| [STR](../../core-rules/abilities/strength.md) **12** (+1) | [DEX](../../core-rules/abilities/dexterity.md) **18** (+4) | [CON](../../core-rules/abilities/constitution.md) **13** (+1) |
|---|---|---|
| Hit Points | Hit Points | 24 |
| Armour Class | Armour Class | 15 |

- **[Arachnid Jump](../../features/actions/arachnid-jump.md) (Bonus Action)**: Jump up, down, and across. Your [Strength](../../core-rules/abilities/strength.md) affects how far you can jump. (Recharge: Per turn.)

- **[Bite](../../features/actions/bite-sharran-spider.md) (Action)**: Bite a target.

- **[Extra Attack](../../features/passive/extra-attack.md)**: You can make an additional free attack after making an unarmed or weapon attack.

## How to learn

Used by creatures: [Viconia DeVir](../../creatures/viconia-devir.md)

## Notes

- Cast by [Viconia DeVir](../../creatures/viconia-devir.md) after using [Castigate Heartform](../level-4/castigate-heartform.md) on a character to professed to fearing "Spiders" during the [Mapping of the Heart](../../locations/mapping-of-the-heart.md).
- The [Frightened](../../conditions/frightened.md) condition applies to the castigated target, while the polymorphing condition applies to Viconia and two of her allies. Interestingly, this beneficial polymorphing still triggers a [Saving Throw](../../core-rules/saving-throws.md).
- The spider transformations function similarly to a [Wild Shape](../../features/actions/wild-shape.md), with the character returning to its previous form after the spider's hit points are depleted.
