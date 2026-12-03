---
id: scarlet-saturation
title_en: Scarlet Saturation
section: features/actions
source_url: https://bg3.wiki/wiki/Scarlet_Saturation
source_revision: 445269
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Shout_MAG_Zhentarim_Bloodfeeding_Critical
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Long rest'
  - 'Duration: 2 turns'
---

# Scarlet Saturation

**Scarlet Saturation** is a special class action available to the wielder of [Rhapsody](../../equipment/weapons/rhapsody.md). After killing three creatures, the wielder can expend all three accumulated [Scarlet Remittance](../../conditions/scarlet-remittance-plus-3.md) charges to deal [critical hit](../../core-rules/critical-hit.md) damage with the next attack. This action is one of the three variants of [Scarlet Feast](scarlet-feast.md).

## Description

If you have a +3 bonus from [Scarlet Remittance](../../conditions/scarlet-remittance-plus-3.md), consume it to make your next attack a [Critical Hit](../../core-rules/critical-hit.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Long rest](../../core-rules/resting.md)
  - Duration: 2 turns

## Technical details

UID

`Shout_MAG_Zhentarim_Bloodfeeding_Critical`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), NoCameraMove, [Stealth](../../spells/technical/stealth-spell-flag.md)

## Condition: Scarlet Saturation

**[Scarlet Saturation](../../conditions/scarlet-saturation-condition.md)**

Duration: 2 turns

- Your next attack is guaranteed to [Critically Hit](../../core-rules/critical-hit.md).

## How to learn

Granted by items:

- [Rhapsody](../../equipment/weapons/rhapsody.md)

This spell is a variation of:<br>[Scarlet Feast](scarlet-feast.md)

## Notes

- This action does not actually turn an attack roll into a critical hit, but instead makes a hit deal critical damage. It is possible to miss with the attack, though the effect is not expended on a miss. Additionally, the critical hit damage from this effect will bypass critical hit immunity from items like the [Adamantine Shield](../../equipment/shields/adamantine-shield.md).

## Bugs

- This effect is only removed when landing a weapon attack, but it will make *any* attack deal critical damage, including unarmed, thrown, or spell attacks.
