---
id: wild-shape-owlbear
title_en: 'Wild Shape: Owlbear'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Owlbear
source_revision: 430888
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Wild Shape actions
- Bugs
uids:
- Shout_WildShape_Owlbear
properties:
  Cost: Action + Wild Shape Charge
---

# Wild Shape: Owlbear

**Wild Shape: Owlbear** is a [Wild Shape](wild-shape.md) form available to [Druids](../../classes/druid.md).

## Description

Take the shape of an **Owlbear** that can [Rupture](rupture.md) the ground and become [Enraged](enrage.md).

Your owlbear shape has a starting health of 65 [hit points](../../core-rules/hit-points.md) that increases every two druid levels.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Wild Shape Charge](../other/wild-shape-charge.md)

## At higher levels

The hit points and damage of the owlbear form increase with druid levels, as shown in the table below:

| Druid level | Hit points | [Claws](claws-owlbear.md) | [Crushing Flight](crushing-flight-owlbear-wild-shape.md) | [Rupture](rupture.md) |
|---|---|---|---|---|
| 6 | 65 | +1d4 | +1d4 | +1d4 |
| 8 | 78 | +1d6 | +1d6 | +1d6 |
| 10 | 94 | +1d6 | +1d6 | +1d6 |
| 12 | 112 | +1d8 | +1d8 | +1d8 |

## Technical details

UID

`Shout_WildShape_Owlbear`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), UnavailableInDialogs

## Condition: Wild Shape: Owlbear

**[Wild Shape: Owlbear](../../conditions/wild-shape-owlbear-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Wild shaped into an Owlbear

### Creature: Owlbear (wild shape)

| [STR](../../core-rules/abilities/strength.md) **20** (+5) | [DEX](../../core-rules/abilities/dexterity.md) **12** (+1) | [CON](../../core-rules/abilities/constitution.md) **17** (+3) |
|---|---|---|
| Hit Points | Hit Points | 65 |
| Armour Class | Armour Class | 15 |
| Movement Speed | Movement Speed | 12 m (40 ft) |
| Size | Size | Large |

- **[Claws](claws-owlbear.md) (Action)**: Lash out with deadly claws and push the target back 1.5 m (5 ft).

- **[Crushing Flight](crushing-flight-owlbear-wild-shape.md) (Bonus Action + Movement Speed)**: Leap at a target to bite it and knock it [Prone](../../conditions/prone.md).

- **[Dismiss Wild Shape](dismiss-wild-shape.md)**: Dismiss your Wild Shape and change back to your original form.

- **[Enrage](enrage.md) (Bonus Action + Rage Charge)**: Give in to the owlbear's base instincts to increase your [Strength](../../core-rules/abilities/strength.md) and [Constitution](../../core-rules/abilities/constitution.md) by 2, gain 12 [temporary hit points](../../core-rules/hit-points.md), and possibly make nearby creatures [Fearful](../../conditions/fearful.md).

- **[Lunar Mend](lunar-mend.md) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](../../spells/spells.md) to regain [Hit Points](../../core-rules/hit-points.md) while wild shaped. You regain 1d8 [Hit Points](../../core-rules/hit-points.md) per spell slot level.

- **[Rupture](rupture.md) (Action)**: Rupture the earth, causing debris to tear through nearby objects and creatures.

## How to learn

Classes:

- Class level 6: [Druid](../../classes/druid.md)

This spell is a variation of:<br>[Wild Shape](wild-shape.md)

## Notes

- The owlbear gains 3 [Rage Charges](../other/rage-charge.md) for [Enrage](enrage.md).*[See: Bugs]*
- The owlbear uses [Crushing Flight](crushing-flight-owlbear-wild-shape.md) to jump by default, including in passive pathing (i.e., when following the main character). This can cause unexpected damage to nearby NPCs, turning them hostile. Thus, it is advised to turn back into Druid form in towns to prevent accidentally provoking the entire populace.
- Crushing Flight can be used deal large amounts of damage by crushing targets from great heights whilst [Enlarged](../../conditions/enlarged.md), see [Owlbear from the top ropes tactic](../../creatures/grym.md) for an in-depth explanation.

## Bugs

- The owlbear loses all [Rage Charges](../other/rage-charge.md) if the player character transforms back to normal for a cutscene or conversation.
