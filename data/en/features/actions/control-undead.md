---
id: control-undead
title_en: Control Undead
section: features/actions
source_url: https://bg3.wiki/wiki/Control_Undead
source_revision: 440604
source_lastmod: '2026-11-28T13:23:27Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Channel Oath actions
uids:
- Target_ControlUndead
properties:
  Cost: Action + Channel Oath Charge
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 6 m (20 ft)'
---

# Control Undead

**Control Undead** is a [Channel Oath](../other/channel-oath-charge.md) action available to those that have chosen the path of the [Oathbreaker](../../classes/subclasses/oathbreaker.md) paladin. This ability allows these paladins to gain control over the undead.

## Description

Use the power of your Oath to gain control over an [undead](../../races/undead.md) creature. The undead will follow you around and attack your enemies.

The target's level must be lower than yours.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Channel Oath Charge](../other/channel-oath-charge.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 6 m (20 ft)

## Technical details

UID

`Target_ControlUndead`

## Condition: Controlled

**[Controlled](https://bg3.wiki/wiki/Controlled)**

Duration: Until [long rest](../../core-rules/resting.md)

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- This [undead](../../races/undead.md) is under the control of a [Paladin](../../classes/paladin.md). It will follow the Paladin and attack their enemies.

## Condition: Controlling Undead

**[Controlling Undead](https://bg3.wiki/wiki/Controlling_Undead)**

Duration: Until [long rest](../../core-rules/resting.md)

- This paladin has control over an undead creature. The creature will follow them and attack their enemies.

## How to learn

Classes:

- Class level 3: [Oathbreaker](../../classes/subclasses/oathbreaker.md)

## Notes

- Despite the name, Control Undead does not allow a character to control the targeted creature. It causes the creature to become an allied NPC that simply attacks the nearest enemy of the caster or follows the caster around if there are no enemies nearby.
- Control of the target is lost if the paladin is [Downed](../../conditions/downed.md) and does not come back if the paladin recovers.
- This can be used on several undead creatures – including some bosses – so long as they are "alive", [undead](../../races/undead.md), a lower level than the caster, and don't have the [Immune to Control Undead](https://bg3.wiki/wiki/Immune_to_Control_Undead) passive.
- NPCs that die due to the [Shadow Curse](https://bg3.wiki/wiki/Shadow_Curse_(condition)) will revive a turn or two later as a [Shadow-Cursed Undead](https://bg3.wiki/wiki/Shadow-Cursed_Undead_(condition)), gaining the undead type and making them susceptible to Control Undead. This, interestingly, can be exploited to capture certain NPCs as a "pet" of sorts until the next long rest.
  - Any Shadow-Cursed Undead NPC under the effect of Control Undead can be pickpocketed without turning hostile until a success. This means that any Act One or Act Two [vendor](https://bg3.wiki/wiki/Vendor) can be killed and then carried or pushed to the [Shadow-Cursed Lands](../../locations/shadow-cursed-lands.md) and then pickpocketed of all their equipment for free.
