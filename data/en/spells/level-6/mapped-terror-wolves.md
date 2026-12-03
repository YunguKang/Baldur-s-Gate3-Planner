---
id: mapped-terror-wolves
title_en: 'Mapped Terror: Wolves'
section: spells/level-6
source_url: https://bg3.wiki/wiki/Mapped_Terror:_Wolves
source_revision: 420808
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Illusion spells
- Actions
uids:
- Target_LOW_HouseOfGrief_ExploitFear_Wolf_2
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: Viconia and two Sharran Novices'
  - 'Recharge: Per combat'
---

# Mapped Terror: Wolves

> For other versions of Mapped Terror, see [Mapped Terror (disambiguation)](https://bg3.wiki/wiki/Mapped_Terror_(disambiguation)).

**Mapped Terror: Wolves** is a [level 6 illusion spell](../spells.md). This spell transforms [Viconia DeVir](../../creatures/viconia-devir.md) and two nearby [Sharran Novices](../../creatures/sharran-novice.md) into vicious wolves. Viconia uses this action if she performs the [Mapping of the Heart](../../locations/mapping-of-the-heart.md) on [Shadowheart](../../creatures/shadowheart.md). It cannot be learned by party members.

## Description

Exploit one of the target's deepest fears by transforming your followers into a pack of wolves.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: [Viconia](../../creatures/viconia-devir.md) and two [Sharran Novices](../../creatures/sharran-novice.md)
  - Recharge: Per combat

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_HouseOfGrief_ExploitFear_Wolf_2`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md)

## Condition: Heartform Terror: Wolf (Viconia)

**[Heartform Terror: Wolf](../../conditions/heartform-terror-wolf-viconia.md)**

- This Sharran knows your fears and has twisted its form into one of them.

### Creature: Sharran Wolf (Viconia)

| [STR](../../core-rules/abilities/strength.md) **12** (+1) | [DEX](../../core-rules/abilities/dexterity.md) **18** (+4) | [CON](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| Hit Points | Hit Points | 91 |
| Armour Class | Armour Class | 13 |

- **[Bite](../../features/actions/bite-sharran-wolf-viconia.md) (Action)**: Bite a target.

- **[Sinister Howl](../../features/actions/sinister-howl.md)**: Push yourself and your pack beyond your limits, giving each member of the pack an additional [Action](../../core-rules/actions.md). (Recharge: Per turn.)

## Condition: Heartform Terror: Wolf

**[Heartform Terror: Wolf](../../conditions/heartform-terror-wolf.md)**

- This Sharran knows your fears and has twisted its form into one of them.

### Creature: Sharran Wolf

| [STR](../../core-rules/abilities/strength.md) **12** (+1) | [DEX](../../core-rules/abilities/dexterity.md) **15** (+2) | [CON](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| Hit Points | Hit Points | 31 |
| Armour Class | Armour Class | 13 |

- **[Bite](../../features/actions/bite-sharran-wolf.md) (Action)**: Bite a target.

## How to learn

Used by creatures: [Viconia DeVir](../../creatures/viconia-devir.md)

## Notes

- This action is cast by [Viconia DeVir](../../creatures/viconia-devir.md) after using [Castigate Heartform](../level-4/castigate-heartform.md) on [Shadowheart](../../creatures/shadowheart.md).
- Viconia and nearby [Sharran Novices](../../creatures/sharran-novice.md) are transformed into wolves. Viconia's wolf form is stronger and has [Sinister Howl](../../features/actions/sinister-howl.md) which grants all of the transformed wolves an additional [Action](../../core-rules/resources.md).
- The wolf transformations function similarly to a [Wild Shape](../../features/actions/wild-shape.md), with the character returning to its previous form after the wolf's hit points are depleted.
