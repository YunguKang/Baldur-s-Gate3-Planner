---
id: blood-sacrifice
title_en: Blood Sacrifice
section: features/actions
source_url: https://bg3.wiki/wiki/Blood_Sacrifice
source_revision: 407693
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Shout_GOB_PainPriest_DaggerSpell
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Creates Area: Blood'
---

# Blood Sacrifice

**Blood Sacrifice** is a class action available only to wielders of the [Ritual Dagger](../../equipment/weapons/ritual-dagger.md). Users can cut themselves as a [Bonus Action](../../core-rules/resources.md) to gain a bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md) for 1 turn.

## Description

Pain is a path to power. Take 1d4 [Slashing](../../core-rules/damage-types/slashing.md) damage to receive +1d4 bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Creates Area: Blood

## Technical details

UID

`Shout_GOB_PainPriest_DaggerSpell`

Spell flags

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## Condition: The Pain Maiden's Blessing

**[The Pain Maiden's Blessing](../../conditions/the-pain-maidens-blessing-condition.md)**

Duration: 1 turn

- Gains a +1d4 bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## Area: Blood

**[Blood](../../core-rules/surfaces/blood-surface.md)**AoE: 1 m (3 ft) Radius Douses unprotected flames. Can be frozen. Type: [Surface](../../core-rules/areas.md)

## How to learn

Granted by items:

- [Ritual Dagger](../../equipment/weapons/ritual-dagger.md)

## Notes

- Some damage riders such as [Lightning Charges](../../conditions/lightning-charges.md) and radiant damage from the [Callous Glow Ring](../../equipment/rings/callous-glow-ring.md) increase the self-damage.
- Effects which reduce incoming slashing damage reduce the self-inflicted damage.

## Bugs

- Even if the user of Blood Sacrifice has [Unstable Blood](../passive/unstable-blood.md), it still generates a [Blood](../../core-rules/surfaces/blood-surface.md) surface rather than an [Unstable Blood](../../core-rules/surfaces/unstable-blood-surface.md) surface.
