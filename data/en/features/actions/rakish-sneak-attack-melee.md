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

> This article is about the melee version of the attack. For the ranged version, see [Rakish Sneak Attack (Ranged)](rakish-sneak-attack-ranged.md).

**Rakish Sneak Attack (Melee)** is a [Swashbuckler](../../classes/subclasses/swashbuckler.md) rogue weapon action which replaces normal [Sneak Attack](../../disambiguation/sneak-attack-disambiguation.md). This ability allows the rogue to exploit an enemy's distraction and deal extra damage to their vulnerable spots with melee weapons.

The weapon must have the [Finesse](../../equipment/weapon-properties/finesse.md) property, but can still utilise Strength if it is higher than Dexterity.

## Description

Deal extra damage to a foe you have [Advantage](../../core-rules/advantage.md) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if you have an ally within that range.

You can't use this attack if you have [Disadvantage](../../core-rules/advantage.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## At higher levels

For every 2 [Swashbuckler](../../classes/subclasses/swashbuckler.md) levels above 3, Rakish Sneak Attack deals an additional 1d6 [Weapon](../../equipment/weapons/weapons.md) damage, up to 6d6 at level 11:

- 3d6 [Weapon](../../equipment/weapons/weapons.md) at level 5
- 4d6 [Weapon](../../equipment/weapons/weapons.md) at level 7
- 5d6 [Weapon](../../equipment/weapons/weapons.md) at level 9
- 6d6 [Weapon](../../equipment/weapons/weapons.md) at level 11

## Technical details

UID

`Target_SneakAttack_Rakish`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), IsSwarmAttack

## Reaction: Rakish Sneak Attack (reaction)

[Rakish Sneak Attack](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(reaction))

Deal extra damage to a foe you have [Advantage](../../core-rules/advantage.md) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if there are no other combatants within 5 m (17 ft) and you have an ally within that range.

You can't use this attack if you have [Disadvantage](../../core-rules/advantage.md).

- Recharge: Per turn
- UID `Interrupt_SneakAttack_Rakish`

## Reaction: Rakish Sneak Attack (Critical Hit)

[Rakish Sneak Attack (Critical Hit)](https://bg3.wiki/wiki/Rakish_Sneak_Attack_(Critical_Hit))

Deal extra damage to a foe you have [Advantage](../../core-rules/advantage.md) against. You can also use this attack without Advantage if there are no other combatants within 2 m (7 ft) of the target, or if there are no other combatants within 5 m (17 ft) and you have an ally within that range.

You can't use this attack if you have [Disadvantage](../../core-rules/advantage.md).

- Recharge: Per turn
- UID `Interrupt_SneakAttack_Rakish_Critical`

## How to learn

Classes:

- Class level 3: [Swashbuckler](../../classes/subclasses/swashbuckler.md)

## Notes

*(see notes from the normal version of [Sneak Attack (Melee)](sneak-attack-melee.md))*

## Bugs

- The tooltip states 2 m (7 ft), but the actual distance is 1.5 m (5 ft).
- This is usable against an enemy combatant regardless of how many additional enemies are near it as long as those additional enemies are not within 1.5 m (5 ft) of the attacker.
  - If an ally of the attacker is within 1.5 m (5 ft) of the attacker, but is not within 1.5 m (5 ft) of the target, this attack will not be usable.
- Rakish Sneak Attack is able to apply twice on a single attack in real time outside of combat. This is done by directly using the Rakish action with sneak attack set to ask.
