---
id: destructive-wrath
title_en: Destructive Wrath
section: features/passive
source_url: https://bg3.wiki/wiki/Destructive_Wrath
source_revision: 432264
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Class features
- Passive features
uids:
- DestructiveWrath
- Interrupt_DestructiveWrath
---

# Destructive Wrath

**Destructive Wrath** is a passive feature/reaction available to [Tempest Domain](https://bg3.wiki/wiki/Tempest_Domain) clerics. This ability allows these clerics to maximise Thunder and Lightning damage rolls by expending a [Channel Divinity Charge](https://bg3.wiki/wiki/Channel_Divinity_Charge).

## Description

When you roll [Thunder](https://bg3.wiki/wiki/Thunder) or [Lightning](https://bg3.wiki/wiki/Lightning) damage, you can use your [Channel Divinity](https://bg3.wiki/wiki/Cleric#Level_2) to deal maximum damage instead.

## Technical details

UID

`DestructiveWrath`

Stats functor context: `OnCastResolved`

## Reaction: Destructive Wrath

Destructive Wrath (Channel Divinity Charge)

When you roll Thunder or Lightning damage, you can use your [Channel Divinity Charge](https://bg3.wiki/wiki/Channel_Divinity_Charge) to deal maximum damage instead.

- Ask
- UID `Interrupt_DestructiveWrath`

## How to learn

Classes:

- Class level 2: [Tempest Domain](https://bg3.wiki/wiki/Tempest_Domain)

## Notes

- The reaction prompt will be shown *before* the attack roll of a triggering action is made. This means it may be wasted on an attack which ends up missing.
- Not every spell or action that deals lightning or thunder damage can trigger this reaction. Below is a list of player-accessible actions that work with Destructive Wrath. These are actions with the `DamageType` field set to `Lightning` or `Thunder`. This field is not consistently set for all actions which actually deal these damage types and is set for some actions that deal no damage at all:
  - [Arrow of Lightning](https://bg3.wiki/wiki/Arrow_of_Lightning)
  - [Call Lightning](https://bg3.wiki/wiki/Call_Lightning) / [Activate Call Lightning](https://bg3.wiki/wiki/Activate_Call_Lightning)
  - [Chain Lightning](https://bg3.wiki/wiki/Chain_Lightning)
  - [Chromatic Orb](https://bg3.wiki/wiki/Chromatic_Orb) / [Sphere of Elemental Balance](https://bg3.wiki/wiki/Sphere_of_Elemental_Balance) (Thunder or lightning variants only)
  - [Divine Strike: Thunder (Ranged)](https://bg3.wiki/wiki/Divine_Strike:_Thunder_(Ranged)) but not [Divine Strike: Thunder (Melee)](https://bg3.wiki/wiki/Divine_Strike:_Thunder_(Melee))
  - [Heart of the Storm](https://bg3.wiki/wiki/Heart_of_the_Storm)
  - [Lightning Arrow](https://bg3.wiki/wiki/Lightning_Arrow)
  - [Lightning Bolt](https://bg3.wiki/wiki/Lightning_Bolt)
  - [Lightning Breath](https://bg3.wiki/wiki/Lightning_Breath)
  - [Shatter](https://bg3.wiki/wiki/Shatter) / [Gong of the Summit](https://bg3.wiki/wiki/Gong_of_the_Summit)
  - [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp) / [Touch of the Storm](https://bg3.wiki/wiki/Touch_of_the_Storm)
  - [Thunderous Smite](https://bg3.wiki/wiki/Thunderous_Smite)
  - [Thunderwave](https://bg3.wiki/wiki/Thunderwave) / [Fist of Four Thunders](https://bg3.wiki/wiki/Fist_of_Four_Thunders)
  - [Witch Bolt](https://bg3.wiki/wiki/Witch_Bolt) / [Activate Witch Bolt](https://bg3.wiki/wiki/Activate_Witch_Bolt)
  - [Wrath of the Storm](https://bg3.wiki/wiki/Wrath_of_the_Storm)
  - [Zephyr Flash](https://bg3.wiki/wiki/Zephyr_Flash) but not [Zephyr Break](https://bg3.wiki/wiki/Zephyr_Break)
- Other actions, even if they deal lightning or thunder damage, *cannot* trigger Destructive Wrath. Notable examples include:
  - [Destructive Wave](https://bg3.wiki/wiki/Destructive_Wave)
  - [Booming Blade](https://bg3.wiki/wiki/Booming_Blade)
  - Making a normal weapon attack with lightning or thunder damage riders

## Bugs

- Destructive Wrath will trigger when casting the lightning or thunder variants of [Glyph of Warding](https://bg3.wiki/wiki/Glyph_of_Warding), but the damage of the ward explosion is unaffected.
- The reaction will also trigger when casting some spells which deal no damage. Destructive Wrath will be wasted if used on these spells:
  - [Bolts of Doom](https://bg3.wiki/wiki/Bolts_of_Doom)
  - [Bone-shaking Thunder](https://bg3.wiki/wiki/Bone-shaking_Thunder)
  - [Conjure Elemental: Air Elemental](https://bg3.wiki/wiki/Conjure_Elemental:_Air_Elemental)
  - [Conjure Elemental: Air Myrmidon](https://bg3.wiki/wiki/Conjure_Elemental:_Air_Myrmidon)
  - [Conjure Elemental: Earth Elemental](https://bg3.wiki/wiki/Conjure_Elemental:_Earth_Elemental)
  - [Conjure Elemental: Earth Myrmidon](https://bg3.wiki/wiki/Conjure_Elemental:_Earth_Myrmidon)
  - [Conjure Minor Elemental: Mud Mephits](https://bg3.wiki/wiki/Conjure_Minor_Elemental:_Mud_Mephits)
  - [Planar Ally: Djinni](https://bg3.wiki/wiki/Planar_Ally:_Djinni)
