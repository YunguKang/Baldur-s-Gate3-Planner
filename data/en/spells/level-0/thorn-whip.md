---
id: thorn-whip
title_en: Thorn Whip
section: spells/level-0
source_url: https://bg3.wiki/wiki/Thorn_Whip
source_revision: 405518
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Transmutation spells
- Spells that gain benefits at higher levels
- Melee spell attacks
- Actions
- Sources of Piercing damage
- Bugs
- Actions that push or pull
uids:
- Target_ThornWhip
properties:
  Cost: Action
  'Damage: 1~6': 1d6 Piercing
  Details:
  - Melee Spell Attack Roll
  - 'Range: 9 m (30 ft)'
  - 'Pulls: 3 m (10 ft)'
---

# Thorn Whip

**Thorn Whip** is a [cantrip (Transmutation)](../spells.md). It deals damage to a target and pulls it closer to the caster.

## Description

Pulls the creature 3 m (10 ft) closer to you.

The target cannot be pulled if it is [Huge](https://bg3.wiki/wiki/Creature_Size) in size.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6**: 1d6 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Range: 9 m (30 ft)
  - Pulls: 3 m (10 ft)

## At higher levels

- At [character level](../../core-rules/character-level.md) 5, the damage increases to 2d6 [Piercing](../../core-rules/damage-types/piercing.md).
- At character level 10, the damage increases to 3d6 [Piercing](../../core-rules/damage-types/piercing.md).

## Technical details

UID

`Target_ThornWhip`

Spell flags

[AddFallDamageOnLand](../technical/addfalldamageonland-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## How to learn

Classes:

- Class level 1: [Druid](../../classes/druid.md) and [Nature Domain](../../classes/subclasses/nature-domain.md) (Domain Spell)
- Class level 3: [Warlock](../../classes/warlock.md) (via [Pact of the Tome](../../features/passive/pact-of-the-tome.md))

Granted by feats: [Magic Initiate: Druid](../../features/passive/magic-initiate-druid.md) and [Spell Sniper](../../features/passive/spell-sniper.md)

Used by creatures: [Harvard Willoughby (Nature's Vengeance)](../../creatures/harvard-willoughby-natures-vengeance.md)

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- Despite having a range of 9 m (30 ft), this cantrip actually uses a melee spell attack roll. This means the caster does not suffer from [Disadvantage](../../core-rules/advantage.md) when attacking in close range. It can also trigger abilities which activate with melee attacks, both from the caster (e.g., [Touch of Death](../../features/actions/touch-of-death.md)) and the enemy (e.g., [Shield Blow](../../features/actions/shield-blow.md)).
- The incantation for Thorn Whip is **Fragilo**, Latin for *"brittle"* or *"frail."*

## Bugs

- This spell lacks an [IsHarmful](../technical/isharmful-spell-flag.md) [spell flag](../technical/spell-flags.md), and as such can target creatures affected by [Sanctuary](../../conditions/sanctuary-condition.md).
