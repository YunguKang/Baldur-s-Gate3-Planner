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

**Thorn Whip** is a [cantrip (Transmutation)](https://bg3.wiki/wiki/Spells). It deals damage to a target and pulls it closer to the caster.

## Description

Pulls the creature 3 m (10 ft) closer to you.

The target cannot be pulled if it is [Huge](https://bg3.wiki/wiki/Creature_Size) in size.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~6**: 1d6 [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - Melee Spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 9 m (30 ft)
  - Pulls: 3 m (10 ft)

## At higher levels

- At [character level](https://bg3.wiki/wiki/Character_level) 5, the damage increases to 2d6 [Piercing](https://bg3.wiki/wiki/Piercing).
- At character level 10, the damage increases to 3d6 [Piercing](https://bg3.wiki/wiki/Piercing).

## Technical details

UID

`Target_ThornWhip`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## How to learn

Classes:

- Class level 1: [Druid](https://bg3.wiki/wiki/Druid) and [Nature Domain](https://bg3.wiki/wiki/Nature_Domain) (Domain Spell)
- Class level 3: [Warlock](https://bg3.wiki/wiki/Warlock) (via [Pact of the Tome](https://bg3.wiki/wiki/Pact_of_the_Tome))

Granted by feats: [Magic Initiate: Druid](https://bg3.wiki/wiki/Magic_Initiate:_Druid) and [Spell Sniper](https://bg3.wiki/wiki/Spell_Sniper)

Used by creatures: [Harvard Willoughby (Nature's Vengeance)](https://bg3.wiki/wiki/Harvard_Willoughby_(Nature%27s_Vengeance))

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks.

## Notes

- Despite having a range of 9 m (30 ft), this cantrip actually uses a melee spell attack roll. This means the caster does not suffer from [Disadvantage](https://bg3.wiki/wiki/Disadvantage) when attacking in close range. It can also trigger abilities which activate with melee attacks, both from the caster (e.g., [Touch of Death](https://bg3.wiki/wiki/Touch_of_Death)) and the enemy (e.g., [Shield Blow](https://bg3.wiki/wiki/Shield_Blow)).
- The incantation for Thorn Whip is **Fragilo**, Latin for *"brittle"* or *"frail."*

## Bugs

- This spell lacks an [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) [spell flag](https://bg3.wiki/wiki/Spell_flags), and as such can target creatures affected by [Sanctuary](https://bg3.wiki/wiki/Sanctuary_(condition)).
