---
id: volley
title_en: Volley
section: features/actions
source_url: https://bg3.wiki/wiki/Volley
source_revision: 444718
source_lastmod: '2026-11-28T13:25:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
uids:
- Target_Volley
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: All non-allied creatures and objects'
---

# Volley

**Volley** is a [Hunter](https://bg3.wiki/wiki/Hunter) ranger weapon action. This ability allows Hunters to attack every enemy in a large area with a ranged weapon rather than a single target.

## Description

Fire a cascade of magical broadheads and bodkin arrows upon nearby foes.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: Normal weapon range
  - AoE: 3 m (10 ft) Radius
  - Targets: All non-allied creatures and objects

## Technical details

UID

`Target_Volley`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Classes:

- Class level 11: [Hunter](https://bg3.wiki/wiki/Hunter)

## Notes

- This is used essentially in place of a normal ranged attack. It cannot hit party members, but it can hit other friendly NPCs. Otherwise, there is no drawback to using this over a normal ranged attack.
- Some properties of items are applied to every creature which is hit but some are applied only to a single creature.
  - There does not seem to be a *simple* rule which creature is affected if only a single creature is affected.
  - It is not obvious which properties apply to every creature and which apply only to a single creature.
  - A list of some useful properties which are applied to every hit enemy:
    - [Amulet of Bhaal](https://bg3.wiki/wiki/Amulet_of_Bhaal): Bleed
    - [Bow of the Banshee](https://bg3.wiki/wiki/Bow_of_the_Banshee): Frightened
    - [Braindrain Gloves](https://bg3.wiki/wiki/Braindrain_Gloves): Mental Fatigue
    - All [Coatings](https://bg3.wiki/wiki/Coatings), excluding: [Oil of Diminution](https://bg3.wiki/wiki/Oil_of_Diminution) (only one creature Reduced, -1 Weapon Enchantment still applies to every roll), [Oil of Bane](https://bg3.wiki/wiki/Oil_of_Bane), and all toxins
    - [Encrusted with Frost](https://bg3.wiki/wiki/Encrusted_with_Frost)
    - [Giantbreaker](https://bg3.wiki/wiki/Giantbreaker): Reeling
    - [Gloves of Baneful Striking](https://bg3.wiki/wiki/Gloves_of_Baneful_Striking): 1d4 penalty to saving throws
    - [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power): Bane
    - [Harold](https://bg3.wiki/wiki/Harold): Bane
    - [Helmet of Arcane Acuity](https://bg3.wiki/wiki/Helmet_of_Arcane_Acuity): Arcane Acuity
    - [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb)
    - [Ring of Spiteful Thunder](https://bg3.wiki/wiki/Ring_of_Spiteful_Thunder): Daze
    - [Titanstring Bow](https://bg3.wiki/wiki/Titanstring_Bow): Additional damage
  - A list of some useful properties which are applied only to a single creature:
    - The following [Coatings](https://bg3.wiki/wiki/Coatings): [Oil of Diminution](https://bg3.wiki/wiki/Oil_of_Diminution) (only one creature Reduced, -1 Weapon Enchantment still applies to every roll), [Oil of Bane](https://bg3.wiki/wiki/Oil_of_Bane), and all toxins
    - [Hat of Fire Acuity](https://bg3.wiki/wiki/Hat_of_Fire_Acuity): Arcane Acuity
    - [Hat of Storm Scion's Power](https://bg3.wiki/wiki/Hat_of_Storm_Scion%27s_Power): Arcane Acuity
    - [Reverberation](https://bg3.wiki/wiki/Reverberation)
    - [Snowburst Ring](https://bg3.wiki/wiki/Snowburst_Ring): Ice surface
- During the beta, the description was "Fire a cascade of arrows upon nearby enemies." After release (Patch #2), the description for this action was blank, and in Patch #8, it was finally updated to the current description.
