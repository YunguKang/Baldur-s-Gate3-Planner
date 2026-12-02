---
id: wild-shape-deep-rothe
title_en: 'Wild Shape: Deep Rothé'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Deep_Rothé
source_revision: 415145
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
uids:
- Shout_WildShape_Combat_DeepRothe
properties:
  Cost: Action + Wild Shape Charge
---

# Wild Shape: Deep Rothé

**Wild Shape: Deep Rothé** is a [Wild Shape](wild-shape.md) form available to [Druids](../../classes/druid.md).

## Description

Assume the shape of a [Deep Rothé](../../creatures/deep-rothe.md) that casts [Dancing Lights (Deep Rothé)](dancing-lights-deep-rothe.md) and [Charges](charge-deep-rothe.md) its enemies. The deep rothé has a starting health of 23 [hit points](../../core-rules/hit-points.md) that increase every two druid levels.

While in animal shape, you can't talk or cast spells. You take on the attributes of your beast form - excluding your [Intelligence](../../core-rules/abilities/intelligence.md), [Wisdom](../../core-rules/abilities/wisdom.md), and [Charisma](../../core-rules/abilities/charisma.md) scores.

When your beast form drops to 0 [hit points](../../core-rules/hit-points.md), you revert to your normal form.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Wild Shape Charge](../other/wild-shape-charge.md)

## At higher levels

The hit points and damage of the Deep Rothé form increase with druid level, as shown in the table below:

| Druid level | Hit points | [Charge](charge-deep-rothe.md) | [Gore](https://bg3.wiki/wiki/Gore_(Deep_Roth%C3%A9)) |
|---|---|---|---|
| 4 | 23 | +1d6 | +1d6 |
| 6 | 28 | +1d6 | +1d6 |
| 8 | 33 | +1d8 | +1d8 |
| 10 | 40 | +1d8 | +1d8 |
| 12 | 48 | +1d10 | +1d10 |

## Technical details

UID

`Shout_WildShape_Combat_DeepRothe`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), UnavailableInDialogs

## Condition: Wild Shape: Deep Rothé

**[Wild Shape: Deep Rothé](../../conditions/wild-shape-deep-rothe-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Wild shaped into a Deep Rothé

### Creature: Deep Rothé

| [STR](../../core-rules/abilities/strength.md) **18** (+4) | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **14** (+2) |
|---|---|---|
| Hit Points | Hit Points | 13 |
| Armour Class | Armour Class | 10 |
| Size | Size | Large |

- **[Charge (Deep Rothé)](charge-deep-rothe.md) (Action + Movement Speed)**: Charge forward, attacking all enemies in the way and possibly knocking them [Prone](../../conditions/prone.md).

- **[Dancing Lights](dancing-lights-deep-rothe.md) (Bonus Action)**: Illuminate a 9 m / 30 ft radius.

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Gore](https://bg3.wiki/wiki/Gore_(Deep_Roth%C3%A9)) (Action)**: Impale a target

- **[Lunar Mend](lunar-mend.md) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](../../spells/spells.md) to regain [Hit Points](../../core-rules/hit-points.md) while wild shaped. You regain 1d8 [Hit Points](../../core-rules/hit-points.md) per spell slot level.

## How to learn

Classes:

- Class level 4: [Druid](../../classes/druid.md)

This spell is a variation of:<br>[Wild Shape](wild-shape.md)
