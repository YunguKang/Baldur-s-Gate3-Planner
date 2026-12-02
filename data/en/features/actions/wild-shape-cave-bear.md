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

> Not to be confused with [Wild Shape: Bear](https://bg3.wiki/wiki/Wild_Shape:_Bear)

**Wild Shape: Cave Bear** is a special [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) form available only to [Halsin](https://bg3.wiki/wiki/Halsin).

## Description

Assume the shape of a cave bear that can [Multiattack](https://bg3.wiki/wiki/Multiattack_(Cave_Bear_Wild_Shape)). The cave bear has a starting health of 36 hit points that increases every two druid levels.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Wild Shape Charge](https://bg3.wiki/wiki/Wild_Shape_Charge)

## At higher levels

Hit points increase to 45, 57, 72, 92, or 117 at druid levels 4, 6, 8, 10, or 12 respectively.

## Technical details

UID

`Shout_DEN_Halsin_WildShape_Bear`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag))

## Condition: Wild Shape: Cave Bear

**[Wild Shape: Cave Bear](https://bg3.wiki/wiki/Wild_Shape:_Cave_Bear_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Wild shaped into a Cave Bear

### Creature: Cave Bear

| [STR](https://bg3.wiki/wiki/Strength) **20** (+5) | [DEX](https://bg3.wiki/wiki/Dexterity) **10** | [CON](https://bg3.wiki/wiki/Constitution) **16** (+3) |
|---|---|---|
| Hit Points | Hit Points | 30 |
| Armour Class | Armour Class | 10 |
| Size | Size | Large |

- **[Claws](https://bg3.wiki/wiki/Claws_(Bear)) (Action)**: Lash out with deadly claws.

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Lunar Mend](https://bg3.wiki/wiki/Lunar_Mend) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](https://bg3.wiki/wiki/Spells#Spell_slots) to regain [Hit Points](https://bg3.wiki/wiki/Hit_Points) while wild shaped. You regain 1d8 [Hit Points](https://bg3.wiki/wiki/Hit_points) per spell slot level.

- **[Multiattack](https://bg3.wiki/wiki/Multiattack_(Cave_Bear_Wild_Shape)) (Action)**: Aim multiple attacks at a target. (Recharge: Per combat.)

## How to learn

Used by creatures: [Halsin](https://bg3.wiki/wiki/Halsin)

## Notes

- Only available to Halsin. He technically knows this ability permanently as a class action, but cannot use it without a [Wild Shape](https://bg3.wiki/wiki/Wild_Shape) charge.
  - This normally requires 2+ [Druid](https://bg3.wiki/wiki/Druid) levels, but the [Wild Shape Charge](https://bg3.wiki/wiki/Wild_Shape_Charge) granted by the [Shapeshifter Hat](https://bg3.wiki/wiki/Shapeshifter_Hat) also qualifies, allowing activation with any build.
  - Since this *always* costs a bonus action to activate, a [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) or [Circle of the Spores](https://bg3.wiki/wiki/Circle_of_the_Spores) Halsin can Wild Shape using either an [Action](https://bg3.wiki/wiki/Resources#Action) (for the regular list, *excluding* Cave Bear) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) (for *only* Cave Bear).

## Bugs

- If Halsin is kept as a low-level spellcaster without 2nd-level spell slots or higher (e.g., a Druid 2 / Barbarian 10 split), [Lunar Mend](https://bg3.wiki/wiki/Lunar_Mend) can be used without spending a spell slot, for 1d8 [Hit Points](https://bg3.wiki/wiki/Hit_points).
- Unlike other Wild Shape forms, Cave Bear lacks the `BlockSpellCast()` restriction, but it still normally cannot cast scrolls because it is considered silenced. The exceptions are spells with no [verbal component](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)) that are not in the character's spellbook, or that depend on an item:
  - Some granted spells: [Activate Witch Bolt](https://bg3.wiki/wiki/Activate_Witch_Bolt), [Heat Metal: Reapply Damage](https://bg3.wiki/wiki/Heat_Metal:_Reapply_Damage), [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam), [Produce Flame: Hurl](https://bg3.wiki/wiki/Produce_Flame:_Hurl), and [Restore Vitality](https://bg3.wiki/wiki/Restore_Vitality)
  - Some scrolls: [Scroll of Hypnotic Pattern](https://bg3.wiki/wiki/Scroll_of_Hypnotic_Pattern) and [Scroll of Ice Knife](https://bg3.wiki/wiki/Scroll_of_Ice_Knife)
  - Using [Metamagic: Subtle Spell](https://bg3.wiki/wiki/Metamagic:_Subtle_Spell) enables all scrolls and the other granted spells: [Activate Call Lightning](https://bg3.wiki/wiki/Activate_Call_Lightning), [Reapply Hex](https://bg3.wiki/wiki/Reapply_Hex), [Reapply Hunter's Mark](https://bg3.wiki/wiki/Reapply_Hunter%27s_Mark), [Recast Sunbeam](https://bg3.wiki/wiki/Recast_Sunbeam), and the recast versions of [Cloudkill](https://bg3.wiki/wiki/Cloudkill), [Eyebite](https://bg3.wiki/wiki/Eyebite), [Telekinesis](https://bg3.wiki/wiki/Telekinesis), and [Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch)
