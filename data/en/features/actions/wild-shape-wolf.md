---
id: wild-shape-wolf
title_en: 'Wild Shape: Wolf'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Wolf
source_revision: 414429
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_WildShape_Wolf_Dire
properties:
  Cost: Action + Wild Shape Charge
---

# Wild Shape: Wolf

**Wild Shape: Wolf** is a [Wild Shape](wild-shape.md) form available to [Druids](../../classes/druid.md).

## Description

Assume the shape of a dire wolf that can [Incite](inciting-howl-wolf.md) allies and [Distract](exposing-bite.md) enemies. The dire wolf has a starting health of 18 [hit points](../../core-rules/hit-points.md) that increase every two druid levels.

While in animal shape, you can't talk or cast spells. You take on the attributes of your beast form - excluding your [Intelligence](../../core-rules/abilities/intelligence.md), [Wisdom](../../core-rules/abilities/wisdom.md), and [Charisma](../../core-rules/abilities/charisma.md) scores.

When your beast form drops to 0 [hit points](../../core-rules/hit-points.md), you revert to your normal form.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Wild Shape Charge](../other/wild-shape-charge.md)

## At higher levels

The hit points and damage of the Wolf form increase with druid level, as shown in the table below:

| Druid level | Hit points | [Bite](https://bg3.wiki/wiki/Bite_(Dire_Wolf)) | [Exposing Bite](exposing-bite.md) |
|---|---|---|---|
| 4 | 25 | +1d6 | +1d6 |
| 6 | 35 | +1d6 | +1d6 |
| 8 | 49 | +1d8 | +1d8 |
| 10 | 69 | +1d8 | +1d8 |
| 12 | 97 | +1d10 | +1d10 |

## Technical details

UID

`Shout_WildShape_Wolf_Dire`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), UnavailableInDialogs

## Condition: Wild Shape: Dire Wolf

**[Wild Shape: Dire Wolf](../../conditions/wild-shape-dire-wolf-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Wild shaped into a Dire Wolf

### Creature: Dire Wolf (wild shape)

| [STR](../../core-rules/abilities/strength.md) **17** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **15** (+2) | [CON](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| Hit Points | Hit Points | 18 |
| Armour Class | Armour Class | 14 |

- **[Bite](https://bg3.wiki/wiki/Bite_(Dire_Wolf)) (Action)**: Bite a target.

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Lunar Mend](lunar-mend.md) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](../../spells/spells.md) to regain [Hit Points](../../core-rules/hit-points.md) while wild shaped. You regain 1d8 [Hit Points](../../core-rules/hit-points.md) per spell slot level.

- **[Inciting Howl](inciting-howl-wolf.md) (Action)**: Gather your pack. Each ally within earshot can move an additional 3 m (10 ft) during their next turn. (Recharge: Per combat.)

- **[Exposing Bite](exposing-bite.md) (Action)**: Nip at a target and distract it. If your attack hits, the next attack against the target from within 2 m (7 ft) will be a [Critical Hit](../../core-rules/critical-hit.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Pack Tactics](https://bg3.wiki/wiki/Pack_Tactics)**: When an ally is within 3 m (10 ft) of your target and is not [Incapacitated](../../conditions/incapacitated-condition.md), your [Attack Rolls](../../core-rules/attacks.md) against the target have [Advantage](../../core-rules/advantage.md).

## How to learn

Classes:

- Class level 2: [Druid](../../classes/druid.md)

This spell is a variation of:<br>[Wild Shape](wild-shape.md)
