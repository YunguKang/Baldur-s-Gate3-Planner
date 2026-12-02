---
id: wild-shape-spider
title_en: 'Wild Shape: Spider'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Spider
source_revision: 415235
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_WildShape_Spider
properties:
  Cost: Action + Wild Shape Charge
---

# Wild Shape: Spider

**Wild Shape: Spider** is a [Wild Shape](wild-shape.md) form available to [Druids](../../classes/druid.md).

## Description

Assume the shape of of a giant spider that can [Enweb](web-spider.md) enemies. The giant spider has a starting health of 20 [hit points](../../core-rules/hit-points.md) that increases every two druid levels.

While in animal shape, you can't talk or cast spells. You take on the attributes of your beast form - excluding your [Intelligence](../../core-rules/abilities/intelligence.md), [Wisdom](../../core-rules/abilities/wisdom.md), and [Charisma](../../core-rules/abilities/charisma.md) scores.

When your beast form drops to 0 [hit points](../../core-rules/hit-points.md), you revert to your normal form.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Wild Shape Charge](../other/wild-shape-charge.md)

## At higher levels

The hit points and damage of the spider form increase with druid levels, as shown in the table below:

| Druid level | Hit points | Bonus [Venomous Bite](https://bg3.wiki/wiki/Venomous_Bite_(Spider_Wild_Shape)) damage |
|---|---|---|
| 2 | 20 | 0 |
| 4 | 26 | +1d6 |
| 6 | 34 | +1d6 |
| 8 | 44 | +1d8 |
| 10 | 57 | +1d8 |
| 12 | 74 | +1d10 |

## Technical details

UID

`Shout_WildShape_Spider`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), UnavailableInDialogs

## Condition: Wild Shape: Giant Spider

**[Wild Shape: Giant Spider](../../conditions/wild-shape-giant-spider-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Wild shaped into a Giant Spider
- Blocks [Enwebbed](../../conditions/enwebbed.md) and [Difficult Terrain: Web](https://bg3.wiki/wiki/Difficult_Terrain:_Web) conditions
- Fall damage reduced by half

### Creature: Giant Spider

| [STR](../../core-rules/abilities/strength.md) **14** (+2) | [DEX](../../core-rules/abilities/dexterity.md) **16** (+3) | [CON](../../core-rules/abilities/constitution.md) **12** (+1) |
|---|---|---|
| Hit Points | Hit Points | 20 |
| Armour Class | Armour Class | 14 |

- **[Arachnid Jump](https://bg3.wiki/wiki/Arachnid_Jump) (Bonus Action)**: Jump up, down, and across. Your [Strength](../../core-rules/abilities/strength.md) affects how far you can jump. (Recharge: Per turn.)

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Lunar Mend](lunar-mend.md) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](../../spells/spells.md) to regain [Hit Points](../../core-rules/hit-points.md) while wild shaped. You regain 1d8 [Hit Points](../../core-rules/hit-points.md) per spell slot level.

- **[Venomous Bite](https://bg3.wiki/wiki/Venomous_Bite_(Spider_Wild_Shape)) (Action)**: Bite a target to deal 1d8 + Dexterity Modifier [Piercing](../../core-rules/damage-types/piercing.md) damage and possibly [Poison](../../conditions/poisoned.md) it.

- **[Web](https://bg3.wiki/wiki/Web_(Spider_Wild_Shape)) (Bonus Action)**: Expel a thick, flammable webbing that slows creatures within and possibly [Enwebs](../../conditions/enwebbed.md) them.

## How to learn

Classes:

- Class level 2: [Druid](../../classes/druid.md)

This spell is a variation of:<br>[Wild Shape](wild-shape.md)

## Notes

- While Wild Shaped as a spider, the druid is immune to [Enwebbed](../../conditions/enwebbed.md) and the movement penalty from walking on [webs](../../core-rules/surfaces/web-surface.md).
