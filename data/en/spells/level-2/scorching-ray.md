---
id: scorching-ray
title_en: Scorching Ray
section: spells/level-2
source_url: https://bg3.wiki/wiki/Scorching_Ray
source_revision: 444867
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Fire damage
- Bugs
uids:
- Projectile_ScorchingRay
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 6~36': 2d6 Fire + 2d6 Fire + 2d6 Fire
  Details:
  - Ranged Spell Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Scorching Ray

> For the equivalent [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) [Monk](https://bg3.wiki/wiki/Monk) spell, see [Embrace of the Inferno](https://bg3.wiki/wiki/Embrace_of_the_Inferno).

**Scorching Ray** is a [level 2 evocation spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to hurl 3 rays of fire at one or more targets within range. Each ray has a separate [Attack Roll](https://bg3.wiki/wiki/Attack_Roll) and deals [Fire](https://bg3.wiki/wiki/Fire) damage.

## Description

Hurl **3** rays of fire. Each ray deals 2d6 [Fire](https://bg3.wiki/wiki/Fire) damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 6~36**: 2d6 [Fire](https://bg3.wiki/wiki/Fire)+ 2d6 [Fire](https://bg3.wiki/wiki/Fire)+ 2d6 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - Ranged Spell [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 18 m (60 ft)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level hurls an additional ray for each spell slot level above 2nd.

## Technical details

UID

`Projectile_ScorchingRay`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 3: [Light Domain](https://bg3.wiki/wiki/Light_Domain) (Domain Spell), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [The Fiend](https://bg3.wiki/wiki/The_Fiend), and [Wizard](https://bg3.wiki/wiki/Wizard)
- Class level 6: [College of Lore](https://bg3.wiki/wiki/College_of_Lore) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))
- Class level 7: [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)
- Class level 8: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster)
- Class level 10: [Bard](https://bg3.wiki/wiki/Bard) (via [Magical Secrets](https://bg3.wiki/wiki/Magical_Secrets))

Granted by items:

- [Circlet of Blasting](https://bg3.wiki/wiki/Circlet_of_Blasting) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))
- [Gloves of Cinder and Sizzle](https://bg3.wiki/wiki/Gloves_of_Cinder_and_Sizzle) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))
- [Hellfire Hand Crossbow](https://bg3.wiki/wiki/Hellfire_Hand_Crossbow) (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))
- [Scroll of Scorching Ray](https://bg3.wiki/wiki/Scroll_of_Scorching_Ray)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Scorching Ray](https://bg3.wiki/wiki/Scroll_of_Scorching_Ray) to their spellbooks.

## Notes

- Any bonus damage provided by passives and conditions is applied to *each* ray. Examples include [Hex](https://bg3.wiki/wiki/Hex), [Elemental Affinity: Damage](https://bg3.wiki/wiki/Elemental_Affinity:_Damage), [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)) and the [Callous Glow Ring](https://bg3.wiki/wiki/Callous_Glow_Ring).
- When interacting with effects like [Death Ward](https://bg3.wiki/wiki/Death_Ward) and dealing multiple ray attacks to the same creature, assuming the 1st attack was sufficient to [down](https://bg3.wiki/wiki/Downed) the creature with Death Ward active, the 2nd attack appears to apply before Death Ward activates. This means that after 2 ray attacks the creature loses Death Ward but remains with 1HP:
  - If the initial attack has 3 rays the creature is downed on the 2nd ray attack and again for an actual kill on the 3rd ray attack.
  - In the case of party members with Death Ward applied, they need to receive 6 ray attacks to actually die: 2 to break down the ward, 1 to get downed and 3 more to fail 3 [Death Saving Throws](https://bg3.wiki/wiki/Death_Saving_Throw). This effect appears to apply to all multi-application attacks such as [Eldritch Blast](https://bg3.wiki/wiki/Eldritch_Blast) and [Magic Missile](https://bg3.wiki/wiki/Magic_Missile) (as of [4.1.1.3669438](https://bg3.wiki/wiki/Patch_notes)).
- The incantation for Scorching Ray is *Ardē*, the Latin command "Burn/blaze!"

## Bugs

- When using upcast Scorching Ray against enemies with reactions that deal damage or impose saving throws on the caster (e.g., many [legendary actions](https://bg3.wiki/wiki/Legendary_actions) and the [Netherbrain's](https://bg3.wiki/wiki/The_Netherbrain) [Retributive Brainquake](https://bg3.wiki/wiki/Retributive_Brainquake)), only the first few rays of Scorching Ray actually fire before the caster is interrupted, usually 2 or 3 depending on the distance between the caster and the target.
