---
id: rakish-sneak-attack-melee
title_en: Rakish Sneak Attack (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Rakish_Sneak_Attack_(Melee)
source_revision: 426303
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Bugs
- Patch 8 content
uids:
- Target_SneakAttack_Rakish
- Interrupt_SneakAttack_Rakish
- Interrupt_SneakAttack_Rakish_Critical
properties:
  Cost: Action
  'Damage: 2~12': Normal weapon damage + 2d6 Weapon
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Rakish Sneak Attack (Melee)

> This article is about the melee version of the attack. For the ranged version, see [Rakish Sneak Attack (Ranged)](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(Ranged)).

**Rakish Sneak Attack (Melee)** is a [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler) rogue weapon action which replaces normal [Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack). This ability allows the rogue to exploit an enemy's distraction and deal extra damage to their vulnerable spots with melee weapons.

The weapon must have the [Finesse](https://bg3.wiki/wiki/Finesse) property, but can still utilise Strength if it is higher than Dexterity.

## Description

Deal extra damage to a foe you have [Advantage](https://bg3.wiki/wiki/Advantage) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if you have an ally within that range.

You can't use this attack if you have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Weapon](https://bg3.wiki/wiki/Weapon)
- **Details**
  - Melee Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## At higher levels

For every 2 [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler) levels above 3, Rakish Sneak Attack deals an additional 1d6 [Weapon](https://bg3.wiki/wiki/Weapon) damage, up to 6d6 at level 11:

- 3d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 5
- 4d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 7
- 5d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 9
- 6d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 11

## Technical details

UID

`Target_SneakAttack_Rakish`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), IsSwarmAttack

## Reaction: Rakish Sneak Attack (reaction)

[Rakish Sneak Attack](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(reaction))

Deal extra damage to a foe you have [Advantage](https://bg3.wiki/wiki/Advantage) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if there are no other combatants within 5 m (17 ft) and you have an ally within that range.

You can't use this attack if you have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

- Recharge: Per turn
- UID `Interrupt_SneakAttack_Rakish`

## Reaction: Rakish Sneak Attack (Critical Hit)

[Rakish Sneak Attack (Critical Hit)](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(Critical_Hit))

Deal extra damage to a foe you have [Advantage](https://bg3.wiki/wiki/Advantage) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if there are no other combatants within 5 m (17 ft) and you have an ally within that range.

You can't use this attack if you have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

- Recharge: Per turn
- UID `Interrupt_SneakAttack_Rakish_Critical`

## How to learn

Classes:

- Class level 3: [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler)

## Notes

*(see notes from the normal version of [Sneak Attack (Melee)](https://bg3.wiki/wiki/Sneak_Attack_(Melee)))*

## Bugs

- The tooltip states 2 m (7 ft), but the actual distance is 1.5 m (5 ft).
- This is usable against an enemy combatant regardless of how many additional enemies are near it as long as those additional enemies are not within 1.5 m (5 ft) of the attacker.
  - If an ally of the attacker is within 1.5 m (5 ft) of the attacker, but is not within 1.5 m (5 ft) of the target, this attack will not be usable.
- Rakish Sneak Attack is able to apply twice on a single attack in real time outside of combat. This is done by directly using the Rakish action with sneak attack set to ask.
