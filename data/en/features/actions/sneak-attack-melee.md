---
id: sneak-attack-melee
title_en: Sneak Attack (Melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Sneak_Attack_(Melee)
source_revision: 426290
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Actions
uids:
- Target_SneakAttack
- Interrupt_SneakAttack
- Interrupt_SneakAttack_Critical
properties:
  Cost: Action
  'Damage: 1~6': Normal weapon damage + 1d6 Weapon
  Details:
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Sneak Attack (Melee)

> "Sneak Attack" redirects here. For the ranged version of the action, see [Sneak Attack (Ranged)](sneak-attack-ranged.md).

**Sneak Attack (Melee)** is a [rogue](../../classes/rogue.md) weapon action and reaction. This ability allows the rogue to exploit an enemy's distraction and deal extra damage to their vulnerable spots with melee weapons.

The weapon must have the [finesse](../../equipment/weapon-properties/finesse.md) property, but can still utilise Strength if it is higher than Dexterity.

## Description

Deal an extra 1d6 damage to a foe you have [Advantage](../../core-rules/advantage.md) against.

Also works if you have an ally within 1.5 m (5 ft) of the target and you don't have [Disadvantage](../../core-rules/advantage.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Weapon](../../equipment/weapons/weapons.md)
- **Details**
  - Range: Normal weapon range
  - Recharge: Per turn

## At higher levels

For every 2 [rogue](../../classes/rogue.md) levels above 1, your Sneak Attack deals an additional 1d6 [Weapon](../../equipment/weapons/weapons.md) damage, up to 6d6 at level 11:

- 2d6 [Weapon](../../equipment/weapons/weapons.md) at level 3
- 3d6 [Weapon](../../equipment/weapons/weapons.md) at level 5
- 4d6 [Weapon](../../equipment/weapons/weapons.md) at level 7
- 5d6 [Weapon](../../equipment/weapons/weapons.md) at level 9
- 6d6 [Weapon](../../equipment/weapons/weapons.md) at level 11

## Technical details

UID

`Target_SneakAttack`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Reaction: Sneak Attack (reaction)

[Sneak Attack](sneak-attack-reaction.md)

Deal extra damage to a foe you have [Advantage](../../core-rules/advantage.md) against.

You can also Sneak Attack targets [Threatened](https://bg3.wiki/wiki/Threatened_(Condition)) by adjacent allies provided you aren't attacking with [Disadvantage](../../core-rules/advantage.md).

- Recharge: Per turn
- UID `Interrupt_SneakAttack`

## Reaction: Sneak Attack (Critical Hit)

[Sneak Attack (Critical Hit)](https://bg3.wiki/wiki/Sneak_Attack_(Critical_Hit))

Deal extra damage to a foe you have [Advantage](../../core-rules/advantage.md) against.

You can also Sneak Attack targets [Threatened](https://bg3.wiki/wiki/Threatened_(Condition)) by adjacent allies provided you aren't attacking with [Disadvantage](../../core-rules/advantage.md).

- Recharge: Per turn
- UID `Interrupt_SneakAttack_Critical`

## How to learn

Classes:

- Class level 1: [Rogue](../../classes/rogue.md)

## Notes

- Sneak Attack can either be used directly through this action, or triggered after landing any other finesse weapon attack as a post-strike reaction. This reaction is configured through the [reaction tab](../../core-rules/actions.md), but it does not cost a [Reaction](../../core-rules/resources.md) resource.
- Sneak Attack can be used once per round and refreshes after the rogue's turn ends. This means it can be used on the rogue's turn and, when so triggered, subsequently an enemy's turn on the same round (e.g. with a [Opportunity Attack](../passive/opportunity-attack.md)). However, if triggered by an enemy on the same round it will not be available during the rogue's next turn.
- If Sneak Attack is applied to a triggering attack via the [reaction](../../core-rules/resources.md) system, it is treated as a [damage rider source](https://bg3.wiki/wiki/Damage_rider_source) (Tactician and lower difficulties only).
- As Sneak Attack requires a [finesse](../../equipment/weapon-properties/finesse.md) weapon, it may not be used with main hand unarmed attacks, but can be used when throwing a finesse weapon.
- The Sneak Attack reaction will trigger when using [Flurry of Blows](flurry-of-blows.md) while wielding a finesse weapon in your main hand, and uses the weapon's damage type.
- When using a weapon attack that hits multiple foes, such as [Whirlwind Attack](whirlwind-attack.md), the Sneak Attack reaction that can trigger from the attack will normally only affect the first target hit. However, when used in real time outside of combat within certain parameters, it can apply to multiple targets in the AoE.
- When dual-wielding, your off hand Sneak Attack uses the damage type of your main hand weapon. For example, if your main hand is a [Practice Sword](../../equipment/weapons/practice-sword.md), your off hand Sneak Attack will deal bludgeoning damage, even if the off hand weapon itself is a piercing weapon. This includes whether the main hand is magical or not – for example, the Practice Sword deals non-magical damage unless an appropriate coating is applied.
