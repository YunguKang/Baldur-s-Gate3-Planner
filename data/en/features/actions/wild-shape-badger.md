---
id: wild-shape-badger
title_en: 'Wild Shape: Badger'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Badger
source_revision: 414424
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_WildShape_Badger
properties:
  Cost: Action + Wild Shape Charge
---

# Wild Shape: Badger

**Wild Shape: Badger** is a [Wild Shape](wild-shape.md) form available to [Druids](../../classes/druid.md).

## Description

Assume the shape of a giant badger that can [Burrow](burrow-badger.md) into the ground. The badger has a starting health of 13 [hit points](../../core-rules/hit-points.md) that increases every two druid levels.

While in animal shape, you can't talk or cast spells. You take on the attributes of your beast form - excluding your [Intelligence](../../core-rules/abilities/intelligence.md), [Wisdom](../../core-rules/abilities/wisdom.md), and [Charisma](../../core-rules/abilities/charisma.md) scores.

When your beast form drops to 0 [hit points](../../core-rules/hit-points.md), you revert to your normal form.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Wild Shape Charge](../other/wild-shape-charge.md)

## At higher levels

The hit points and damage of the badger form increase with druid levels, as shown in the table below:

| Druid level | Hit points | [Bite](https://bg3.wiki/wiki/Bite_(Badger)) | [Claws](https://bg3.wiki/wiki/Claws_(Badger)) |  |
|---|---|---|---|---|
| 2 | 13 | 0 | 0 |  |
| 4 | 17 | +1d6 | +1d6 |  |
| 6 | 22 | +1d6 | +1d6 |  |
| 8 | 29 | +1d8 | +1d8 |  |
| 10 | 37 | +1d8 | +1d8 |  |
| 12 | 49 | +1d10 | +1d10 |  |

## Technical details

UID

`Shout_WildShape_Badger`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), UnavailableInDialogs

## Condition: Wild Shape: Badger

**[Wild Shape: Badger](../../conditions/wild-shape-badger-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Wild shaped into a Badger

### Creature: Badger

| [STR](../../core-rules/abilities/strength.md) **14** (+2) | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| Hit Points | Hit Points | 13 |
| Armour Class | Armour Class | 10 |

- **[Bite](https://bg3.wiki/wiki/Bite_(Badger)) (Action)**: Bite a target.

- **[Claws](https://bg3.wiki/wiki/Claws_(Badger)) (Action)**: Lash out with deadly claws.

- **[Burrow](burrow-badger.md) (Action + Movement Speed)**: Burrow into the ground and emerge at the target position, possibly knocking nearby creatures [Prone](../../conditions/prone.md).

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Lunar Mend](lunar-mend.md) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](../../spells/spells.md) to regain [Hit Points](../../core-rules/hit-points.md) while wild shaped. You regain 1d8 [Hit Points](../../core-rules/hit-points.md) per spell slot level.

## How to learn

Classes:

- Class level 2: [Druid](../../classes/druid.md)

This spell is a variation of:<br>[Wild Shape](wild-shape.md)
