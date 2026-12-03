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

**Destructive Wrath** is a passive feature/reaction available to [Tempest Domain](../../classes/subclasses/tempest-domain.md) clerics. This ability allows these clerics to maximise Thunder and Lightning damage rolls by expending a [Channel Divinity Charge](../other/channel-divinity-charge.md).

## Description

When you roll [Thunder](../../core-rules/damage-types/thunder.md) or [Lightning](../../core-rules/damage-types/lightning.md) damage, you can use your [Channel Divinity](../../classes/cleric.md) to deal maximum damage instead.

## Technical details

UID

`DestructiveWrath`

Stats functor context: `OnCastResolved`

## Reaction: Destructive Wrath

Destructive Wrath (Channel Divinity Charge)

When you roll Thunder or Lightning damage, you can use your [Channel Divinity Charge](../other/channel-divinity-charge.md) to deal maximum damage instead.

- Ask
- UID `Interrupt_DestructiveWrath`

## How to learn

Classes:

- Class level 2: [Tempest Domain](../../classes/subclasses/tempest-domain.md)

## Notes

- The reaction prompt will be shown *before* the attack roll of a triggering action is made. This means it may be wasted on an attack which ends up missing.
- Not every spell or action that deals lightning or thunder damage can trigger this reaction. Below is a list of player-accessible actions that work with Destructive Wrath. These are actions with the `DamageType` field set to `Lightning` or `Thunder`. This field is not consistently set for all actions which actually deal these damage types and is set for some actions that deal no damage at all:
  - [Arrow of Lightning](../../items/consumables/arrow-of-lightning.md)
  - [Call Lightning](../../spells/level-3/call-lightning.md) / [Activate Call Lightning](../../spells/level-3/activate-call-lightning.md)
  - [Chain Lightning](../../spells/level-6/chain-lightning.md)
  - [Chromatic Orb](../../spells/level-1/chromatic-orb.md) / [Sphere of Elemental Balance](../actions/sphere-of-elemental-balance.md) (Thunder or lightning variants only)
  - [Divine Strike: Thunder (Ranged)](../actions/divine-strike-thunder-ranged.md) but not [Divine Strike: Thunder (Melee)](../actions/divine-strike-thunder-melee.md)
  - [Heart of the Storm](heart-of-the-storm.md)
  - [Lightning Arrow](../../spells/level-3/lightning-arrow.md)
  - [Lightning Bolt](../../spells/level-3/lightning-bolt.md)
  - [Lightning Breath](../actions/lightning-breath.md)
  - [Shatter](../../spells/level-2/shatter.md) / [Gong of the Summit](../actions/gong-of-the-summit.md)
  - [Shocking Grasp](../../spells/level-0/shocking-grasp.md) / [Touch of the Storm](../actions/touch-of-the-storm.md)
  - [Thunderous Smite](../../spells/level-1/thunderous-smite.md)
  - [Thunderwave](../../spells/level-1/thunderwave.md) / [Fist of Four Thunders](../actions/fist-of-four-thunders.md)
  - [Witch Bolt](../../spells/level-1/witch-bolt.md) / [Activate Witch Bolt](../../spells/level-0/activate-witch-bolt.md)
  - [Wrath of the Storm](wrath-of-the-storm.md)
  - [Zephyr Flash](../actions/zephyr-flash.md) but not [Zephyr Break](../actions/zephyr-break.md)
- Other actions, even if they deal lightning or thunder damage, *cannot* trigger Destructive Wrath. Notable examples include:
  - [Destructive Wave](../../spells/level-5/destructive-wave.md)
  - [Booming Blade](../../spells/level-0/booming-blade.md)
  - Making a normal weapon attack with lightning or thunder damage riders

## Bugs

- Destructive Wrath will trigger when casting the lightning or thunder variants of [Glyph of Warding](../../spells/level-3/glyph-of-warding.md), but the damage of the ward explosion is unaffected.
- The reaction will also trigger when casting some spells which deal no damage. Destructive Wrath will be wasted if used on these spells:
  - [Bolts of Doom](../../spells/level-4/bolts-of-doom.md)
  - [Bone-shaking Thunder](../../spells/level-4/bone-shaking-thunder.md)
  - [Conjure Elemental: Air Elemental](../../spells/level-5/conjure-elemental-air-elemental.md)
  - [Conjure Elemental: Air Myrmidon](../../spells/level-6/conjure-elemental-air-myrmidon.md)
  - [Conjure Elemental: Earth Elemental](../../spells/level-5/conjure-elemental-earth-elemental.md)
  - [Conjure Elemental: Earth Myrmidon](../../spells/level-6/conjure-elemental-earth-myrmidon.md)
  - [Conjure Minor Elemental: Mud Mephits](../../spells/level-4/conjure-minor-elemental-mud-mephits.md)
  - [Planar Ally: Djinni](../../spells/level-6/planar-ally-djinni.md)
