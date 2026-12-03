---
id: wild-shape-cave-bear
title_en: 'Wild Shape: Cave Bear'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Cave_Bear
source_revision: 448744
source_lastmod: '2026-11-30T10:43:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
- Bugs
uids:
- Shout_DEN_Halsin_WildShape_Bear
properties:
  Cost: Bonus Action + Wild Shape Charge
---

# Wild Shape: Cave Bear

> Not to be confused with [Wild Shape: Bear](wild-shape-bear.md)

**Wild Shape: Cave Bear** is a special [Wild Shape](wild-shape.md) form available only to [Halsin](../../creatures/halsin.md).

## Description

Assume the shape of a cave bear that can [Multiattack](multiattack-cave-bear-wild-shape.md). The cave bear has a starting health of 36 hit points that increases every two druid levels.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Wild Shape Charge](../other/wild-shape-charge.md)

## At higher levels

Hit points increase to 45, 57, 72, 92, or 117 at druid levels 4, 6, 8, 10, or 12 respectively.

## Technical details

UID

`Shout_DEN_Halsin_WildShape_Bear`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Wild Shape: Cave Bear

**[Wild Shape: Cave Bear](../../conditions/wild-shape-cave-bear-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Wild shaped into a Cave Bear

### Creature: Cave Bear

| [STR](../../core-rules/abilities/strength.md) **20** (+5) | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **16** (+3) |
|---|---|---|
| Hit Points | Hit Points | 30 |
| Armour Class | Armour Class | 10 |
| Size | Size | Large |

- **[Claws](claws-bear.md) (Action)**: Lash out with deadly claws.

- **[Dismiss Wild Shape](dismiss-wild-shape.md)**: Dismiss your Wild Shape and change back to your original form.

- **[Lunar Mend](lunar-mend.md) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](../../spells/spells.md) to regain [Hit Points](../../core-rules/hit-points.md) while wild shaped. You regain 1d8 [Hit Points](../../core-rules/hit-points.md) per spell slot level.

- **[Multiattack](multiattack-cave-bear-wild-shape.md) (Action)**: Aim multiple attacks at a target. (Recharge: Per combat.)

## How to learn

Used by creatures: [Halsin](../../creatures/halsin.md)

## Notes

- Only available to Halsin. He technically knows this ability permanently as a class action, but cannot use it without a [Wild Shape](wild-shape.md) charge.
  - This normally requires 2+ [Druid](../../classes/druid.md) levels, but the [Wild Shape Charge](../other/wild-shape-charge.md) granted by the [Shapeshifter Hat](../../equipment/headwear/shapeshifter-hat.md) also qualifies, allowing activation with any build.
  - Since this *always* costs a bonus action to activate, a [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) or [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) Halsin can Wild Shape using either an [Action](../../core-rules/resources.md) (for the regular list, *excluding* Cave Bear) or a [Bonus Action](../../core-rules/resources.md) (for *only* Cave Bear).

## Bugs

- If Halsin is kept as a low-level spellcaster without 2nd-level spell slots or higher (e.g., a Druid 2 / Barbarian 10 split), [Lunar Mend](lunar-mend.md) can be used without spending a spell slot, for 1d8 [Hit Points](../../core-rules/hit-points.md).
- Unlike other Wild Shape forms, Cave Bear lacks the `BlockSpellCast()` restriction, but it still normally cannot cast scrolls because it is considered silenced. The exceptions are spells with no [verbal component](../../spells/technical/hasverbalcomponent-spell-flag.md) that are not in the character's spellbook, or that depend on an item:
  - Some granted spells: [Activate Witch Bolt](../../spells/level-0/activate-witch-bolt.md), [Heat Metal: Reapply Damage](../../spells/level-2/heat-metal-reapply-damage.md), [Move Moonbeam](../../spells/level-2/move-moonbeam.md), [Produce Flame: Hurl](../../spells/level-0/produce-flame-hurl.md), and [Restore Vitality](../../spells/level-3/restore-vitality.md)
  - Some scrolls: [Scroll of Hypnotic Pattern](../../items/consumables/scroll-of-hypnotic-pattern.md) and [Scroll of Ice Knife](../../items/consumables/scroll-of-ice-knife.md)
  - Using [Metamagic: Subtle Spell](../passive/metamagic-subtle-spell.md) enables all scrolls and the other granted spells: [Activate Call Lightning](../../spells/level-3/activate-call-lightning.md), [Reapply Hex](reapply-hex.md), [Reapply Hunter's Mark](../../spells/level-1/reapply-hunters-mark.md), [Recast Sunbeam](../../spells/level-6/recast-sunbeam.md), and the recast versions of [Cloudkill](../../spells/level-5/cloudkill.md), [Eyebite](../../spells/level-6/eyebite.md), [Telekinesis](../../spells/level-5/telekinesis.md), and [Vampiric Touch](../../spells/level-3/vampiric-touch.md)
