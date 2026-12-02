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

> This article is about the on-hit reaction. For the corresponding passive feature, see [Channel Divinity: Touch of Death](https://bg3.wiki/wiki/Channel_Divinity:_Touch_of_Death).

**Touch of Death** is a [Death Domain](https://bg3.wiki/wiki/Death_Domain) cleric reaction which allows the cleric to deal extra [Necrotic](https://bg3.wiki/wiki/Necrotic) damage after a melee attack.

## Description

When hitting a creature with a melee attack, [Channel Divinity Charges](https://bg3.wiki/wiki/Channel_Divinity_Charge) can be used to deal extra [Necrotic](https://bg3.wiki/wiki/Necrotic) damage.

## Properties

- **Cost**: [Channel Divinity Charge](https://bg3.wiki/wiki/Channel_Divinity_Charge)
- **Damage: 5 + modifiers**: 5 + (2 × Cleric level) [Necrotic](https://bg3.wiki/wiki/Necrotic)

## Technical details

UID

`Interrupt_ChannelDivinity_TouchOfDeath`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

## How to learn

Granted by features:

- [Channel Divinity: Touch of Death](https://bg3.wiki/wiki/Channel_Divinity:_Touch_of_Death)

## Notes

- This can trigger from any melee attack roll, including spells which require a melee attack roll, such as [Inflict Wounds](https://bg3.wiki/wiki/Inflict_Wounds) and [Vampiric Touch](https://bg3.wiki/wiki/Vampiric_Touch).
- When used with Vampiric Touch, this bonus damage does *not* increase the siphoned healing amount.
- Any spell with an attack roll can be turned into a melee attack spell with [Daredevil Proximity](https://bg3.wiki/wiki/Daredevil_Proximity), allowing it to also trigger Touch of Death.
  - In particular, [Bone Chill](https://bg3.wiki/wiki/Bone_Chill) also benefits from [Reaper](https://bg3.wiki/wiki/Reaper), so it can make two melee attacks with a single casting while Daredevil Proximity is active. Touch of Death can be triggered against both targets, though this does consume 2 [Channel Divinity Charges](https://bg3.wiki/wiki/Channel_Divinity_Charge), as expected.

## Bugs

- The tooltip incorrectly displays the bonus damage as 5 + 2d12 [Necrotic](https://bg3.wiki/wiki/Necrotic) at all cleric levels. It is displayed correctly in the combat log.
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from the [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy).
- The Necrotic damage dealt by this reaction is [non-magical](https://bg3.wiki/wiki/Resistances#Resistance), except in Honour mode, where it is magical.
- This reaction uses the icon for [Wasteland Wanderer: Poison](https://bg3.wiki/wiki/Wasteland_Wanderer:_Poison) instead of [Channel Divinity: Touch of Death](https://bg3.wiki/wiki/Channel_Divinity:_Touch_of_Death).
