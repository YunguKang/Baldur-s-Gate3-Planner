---
id: hellish-rebuke
title_en: Hellish Rebuke
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hellish_Rebuke
source_revision: 446560
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Reactions
- Sources of Fire damage
- Bugs
uids:
- Target_HellishRebuke
- Interrupt_HellishRebuke
properties:
  Cost: Reaction + Level 1 Spell Slot
  'Damage: 2~20': 2d10 Fire (Dexterity Saving Throw to halve)
---

# Hellish Rebuke

> See also: [Infernal Legacy: Hellish Rebuke](infernal-legacy-hellish-rebuke.md)

**Hellish Rebuke** is a [level 1 evocation spell](../spells.md). It allows spellcasters to surround a creature in hellfire that deals [Fire](../../core-rules/damage-types/fire.md) damage as a [Reaction](../../core-rules/resources.md) when taking damage from them.

## Description

React to your next attacker with flames that deal 2d10 [Fire](../../core-rules/damage-types/fire.md) damage.

On a successful save, the target still takes half damage.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 2~20**: 2d10 [Fire](../../core-rules/damage-types/fire.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to halve)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Deals an additional 1d10 [Fire](../../core-rules/damage-types/fire.md) damage per level.

## Technical details

UID

`Target_HellishRebuke`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Reaction: Hellish Rebuke

Hellish Rebuke (Reaction + Level 1 Spell Slot)

React to your next attacker with flames that deal 2d10 [Fire](../../core-rules/damage-types/fire.md).

- Ask
- UID `Interrupt_HellishRebuke`

## How to learn

Classes:

- Class level 1: [Warlock](../../classes/warlock.md)
- Class level 3: [Oathbreaker](../../classes/subclasses/oathbreaker.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by feats: [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md)

Used by creatures: [Fire Myrmidon](../../creatures/fire-myrmidon.md) and [Wild Shape: Fire Myrmidon](../../features/actions/wild-shape-fire-myrmidon.md)

## Notes

- [Asmodeus tieflings](../../races/tiefling.md) receive a unique variant, [Infernal Legacy: Hellish Rebuke](infernal-legacy-hellish-rebuke.md), which they can cast at the equivalent of level 2 once per [long rest](../../core-rules/resting.md) and does not cost a spell slot.
- A barbarian can cast this spell while using [Rage](../../features/actions/rage.md).
- A character who learns Hellish Rebuke as a warlock spell but has regular (non-warlock) spell slots may use regular spell slots over warlock spell slots.

## Bugs

- When upcast to spell slot level 5 or 6, the damage from Hellish Rebuke is reduced by [Evasion](../../features/passive/evasion.md), whereas the lower-level versions are not.
- There are multiple bugs involving how Hellish Rebuke displays when upcasting:
  - When upcast to spell slot level 3 or 4, Hellish Rebuke's *damage tooltip* states it only deals 2d10 [Fire](../../core-rules/damage-types/fire.md) damage. The actual damage dealt is the correct amount for the spell slot level used.
  - When upcast to spell slot level 5 or 6, Hellish Rebuke's *description* states it only deals 2d10 [Fire](../../core-rules/damage-types/fire.md) damage. The actual damage dealt is the correct amount for the spell slot level used.
