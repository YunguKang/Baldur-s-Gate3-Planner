---
id: touch-of-death
title_en: Touch of Death
section: features/actions
source_url: https://bg3.wiki/wiki/Touch_of_Death
source_revision: 433638
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_ChannelDivinity_TouchOfDeath
properties:
  Cost: Channel Divinity Charge
  'Damage: 5 + modifiers': 5 + (2 × Cleric level) Necrotic
---

# Touch of Death

> This article is about the on-hit reaction. For the corresponding passive feature, see [Channel Divinity: Touch of Death](../passive/channel-divinity-touch-of-death.md).

**Touch of Death** is a [Death Domain](../../classes/subclasses/death-domain.md) cleric reaction which allows the cleric to deal extra [Necrotic](../../core-rules/damage-types/necrotic.md) damage after a melee attack.

## Description

When hitting a creature with a melee attack, [Channel Divinity Charges](../other/channel-divinity-charge.md) can be used to deal extra [Necrotic](../../core-rules/damage-types/necrotic.md) damage.

## Properties

- **Cost**: [Channel Divinity Charge](../other/channel-divinity-charge.md)
- **Damage: 5 + modifiers**: 5 + (2 × Cleric level) [Necrotic](../../core-rules/damage-types/necrotic.md)

## Technical details

UID

`Interrupt_ChannelDivinity_TouchOfDeath`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

## How to learn

Granted by features:

- [Channel Divinity: Touch of Death](../passive/channel-divinity-touch-of-death.md)

## Notes

- This can trigger from any melee attack roll, including spells which require a melee attack roll, such as [Inflict Wounds](../../spells/level-1/inflict-wounds.md) and [Vampiric Touch](../../spells/level-3/vampiric-touch.md).
- When used with Vampiric Touch, this bonus damage does *not* increase the siphoned healing amount.
- Any spell with an attack roll can be turned into a melee attack spell with [Daredevil Proximity](../passive/daredevil-proximity.md), allowing it to also trigger Touch of Death.
  - In particular, [Bone Chill](../../spells/level-0/bone-chill.md) also benefits from [Reaper](../passive/reaper.md), so it can make two melee attacks with a single casting while Daredevil Proximity is active. Touch of Death can be triggered against both targets, though this does consume 2 [Channel Divinity Charges](../other/channel-divinity-charge.md), as expected.

## Bugs

- The tooltip incorrectly displays the bonus damage as 5 + 2d12 [Necrotic](../../core-rules/damage-types/necrotic.md) at all cleric levels. It is displayed correctly in the combat log.
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from the [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md).
- The Necrotic damage dealt by this reaction is [non-magical](../../core-rules/resistances.md), except in Honour mode, where it is magical.
- This reaction uses the icon for [Wasteland Wanderer: Poison](../passive/wasteland-wanderer-poison.md) instead of [Channel Divinity: Touch of Death](../passive/channel-divinity-touch-of-death.md).
