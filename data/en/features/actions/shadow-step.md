---
id: shadow-step
title_en: Shadow Step
section: features/actions
source_url: https://bg3.wiki/wiki/Shadow_Step
source_revision: 423057
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Teleportation actions
uids:
- Target_ShadowStep
- Target_LOW_HouseOfGrief_ShadowStep
- Target_SHA_Justiciar_ShadowStep
properties:
  Cost: Bonus Action
  Details: 'Range: 18 m (60 ft)'
---

# Shadow Step

> Not to be confused with [Shadow Walk](shadow-walk.md)

**Shadow Step** is a [Way of Shadow](../../classes/subclasses/way-of-shadow.md) monk class action. It allows a monk to enter the shadows and reappear at a distant, [obscure](../../core-rules/obscurity.md) location, gaining [Advantage](../../core-rules/advantage.md) on their next melee attack.

## Description

Teleport from shadow to shadow.

Afterwards, you have [Advantage](../../core-rules/advantage.md) on your next melee [Attack Roll](../../core-rules/attacks.md).

Area must be Lightly or Heavily Obscured.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**: Range: 18 m (60 ft)

## Technical details

UIDs

`Target_ShadowStep`

Player-accessible monk action

`Target_LOW_HouseOfGrief_ShadowStep`

NPC-exclusive version used by Sharrans in the House of Grief

`Target_SHA_Justiciar_ShadowStep`

NPC-exclusive version used by undead Sharrans in the Shadow-Cursed Lands

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Shadow Step

**[Shadow Step](../../conditions/shadow-step-condition.md)**

Duration: 1 turn

- Affected entity has [Advantage](../../core-rules/advantage.md) on their next melee [Attack Roll](../../core-rules/attacks.md)

## How to learn

Classes:

- Class level 6: [Way of Shadow](../../classes/subclasses/way-of-shadow.md)

Used by creatures: [Charismatic Sentinel](../../creatures/charismatic-sentinel.md), [Fredrichk](../../creatures/fredrichk.md), [Intelligent Sentinel](../../creatures/intelligent-sentinel.md), [Justiciar Nightweaver](../../creatures/justiciar-nightweaver.md), [Justiciar Soulhunter](../../creatures/justiciar-soulhunter.md), [Lyrthindor](../../creatures/lyrthindor.md), [Mirie](../../creatures/mirie.md), [Sharran Fidelian](../../creatures/sharran-fidelian.md), [Viconia DeVir](../../creatures/viconia-devir.md), and [Wise Sentinel](../../creatures/wise-sentinel.md)

## Notes

- Neither the starting position nor the destination can be a [Clear Area](../../conditions/clear-area.md).
- As of Patch 5, this ability no longer has a verbal component, and thus can be cast while [Silenced](../../conditions/silenced.md).

## Related features

- [Shadow Teleport (Meazel)](shadow-teleport-meazel.md) - Similar action used by [meazels](../../races/meazel.md)
- [Shadow Teleport (Meenlock)](shadow-teleport-meenlock.md) - Similar action used by [meenlocks](../../races/meenlock.md)
- [Shadow Teleportation](shadow-teleportation.md) - Similar action granted by the [Dark Justiciar Boots](../../equipment/footwear/dark-justiciar-boots.md)
- [Shadow Walk](shadow-walk.md) - Similar action available to [Shadow Magic](../../classes/subclasses/shadow-magic.md) sorcerers at level 11
