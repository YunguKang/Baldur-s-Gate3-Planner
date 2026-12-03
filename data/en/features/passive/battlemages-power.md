---
id: battlemages-power
title_en: Battlemage's Power
section: features/passive
source_url: https://bg3.wiki/wiki/Battlemage's_Power
source_revision: 432109
source_lastmod: '2026-11-28T13:25:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Gish_ArcaneAcuity_Gloves_Passive
properties:
  _: 'Recharge: Per attack'
---

# Battlemage's Power

**Battlemage's Power** is a passive feature that enhances the user's spellcasting whenever they damage a foe with a weapon attack spell.

## Description

When you hit a target with a spell or cantrip that uses a weapon, you gain [Arcane Acuity](../../conditions/arcane-acuity.md).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Gish_ArcaneAcuity_Gloves_Passive`

Property flags: OncePerAttack

Stats functor context: `OnStatusApply`

## Condition: Arcane Acuity

**[Arcane Acuity](../../conditions/arcane-acuity.md)**

Duration: 2 turns

- Affected entity has a +1 bonus to its spell [Attack Rolls](../../core-rules/attacks.md) and spell [Difficulty Class](../../core-rules/dice-rolls.md) for each remaining turn.
- Reduce the duration by 2 each time the entity takes damage.

## How to learn

Granted by the equipment:

- [Gloves of Battlemage's Power](../../equipment/handwear/gloves-of-battlemages-power.md)

## Notes

- The spells that can trigger this effect are:
  - Any [smite](../../spells/other/smite.md) spell (and also [Divine Smite](../actions/divine-smite.md)). Casting a smite spell and then reacting with Divine Smite will trigger Battlemage's Power twice.
  - [Booming Blade](../../spells/level-0/booming-blade.md)
  - [Ensnaring Strike (Melee)](../../spells/level-1/ensnaring-strike-melee.md) and [Ensnaring Strike (Ranged)](../../spells/level-1/ensnaring-strike-ranged.md)
  - [Hail of Thorns](../../spells/level-1/hail-of-thorns.md)
  - Any damage dealt while wielding a normal, non-permanent [Flame Blade](../../spells/level-2/flame-blade.md) in the main hand. The damage can be from any source such as weapon attacks, spell damage (including each dart from [Magic Missile](../../spells/level-1/magic-missile.md)), or even damage from status effects like [Burning](../../conditions/burning.md). Battlemage's Power does not trigger if the conjured weapon is in the off-hand, even if attacking with the conjured weapon.
  - Weapon attacks with [Shadow Blade (weapon)](../../equipment/weapons/shadow-blade-weapon.md)

## Bugs

- The reader is advised that Battlemage's Power appears to have some of the most complex and unintuitive behaviour in the game, making it difficult to distinguish what is actually a bug.
  - Any damage dealt while wielding a normal, non-permanent Flame Blade in the main hand triggers Battlemage's Power. The damage can be from any source such as weapon attacks, spell damage (including each dart from [Magic Missile](../../spells/level-1/magic-missile.md) and each blast from [Eldritch Blast](../../spells/level-0/eldritch-blast.md)), or even damage from status effects like [Burning](../../conditions/burning.md). Battlemage's Power does not trigger if the conjured weapons are in the off-hand, even if attacking with the conjured weapon. This only works with a normal, temporary Flame Blade summoned by the corresponding spell and not with a permanent Flame Blade acquired through [hireling exploit](../../spells/level-2/flame-blade.md). This effect also used to work while wielding a Shadow Blade in the main hand, but this was removed in a hotfix after Patch 8.
  - Battlemage's Power does not function with the [Mephistopheles Tiefling](../../races/tiefling.md) version of Flame Blade, as this version has a different condition applied to it which is not listed in the `ArcaneAcuityGlovesCondition().khn` script.
  - [Throwing](../actions/throw.md) [Healing Potions](../../items/consumables/potions.md) and [Grenades](../../items/consumables/grenades.md) triggers Battlemage's Power, even without hitting any target.
  - Reaction Smites provide acuity if and only if the triggering attack provided acuity. If the source attack does trigger Battlemage's Power, reaction smite triggers them a second time, for a total of +4 Acuity.
  - All of the following provide Acuity:
    - Persistent AoE spell effects like [Cloudkill](../../spells/level-5/cloudkill.md) and [Wall of Fire](../../spells/level-4/wall-of-fire.md)
    - Every status in the game which deals damage attributed to the wearer triggers Battlemage's Power. For example, [Burning](../../conditions/burning.md) and [Electrocuted](../../conditions/electrocuted.md).
    - Fall damage caused by the wearer
    - Some miscellaneous effects like the [Holy Lance Helm](../../equipment/headwear/holy-lance-helm.md)
  - Retaliation effects do not trigger Battlemage's Power.
    - This includes `onHit` effects such as [Armour of Agathys](../../spells/level-1/armour-of-agathys.md) and [Fire Shield](../../spells/level-4/fire-shield.md); `onDamage` effects such as [Fleshmelter Cloak](../../equipment/cloaks/fleshmelter-cloak.md); and `onMiss` effects such as [Shield of Scorching Reprisal](../../equipment/shields/shield-of-scorching-reprisal.md).
  - Battlemage's Power is meant to have a `OncePerAttack` restriction, meaning they should only provide Acuity once per damaging event. However, the OncePerAttack limit gets reset every time the player character performs any effect which targets any in-game entity, whether that entity is an enemy, an ally, or the wearer themself.
    - This includes regular attacks as well as self-target abilities like [Dash](../actions/dash.md) and [Rage](../actions/rage.md).
    - This also includes effects the game considers an "attack" (due to underlying code) such as: using the Perform action (including in combat), speaking with the [Sentient Amulet](../../disambiguation/sentient-amulet.md) (including in combat), targeting someone with the ability check version of [Bend Luck](../actions/bend-luck.md), and provoking an attack of opportunity (though if the wearer takes damage from it, they lose 2 Acuity).
  - Explosions also reset the gloves' once per attack limit. This includes the AOE "explosions" from [Hamarhraft](../../equipment/weapons/hamarhraft.md) and [Luminous Armour](../../equipment/armour/luminous-armour.md) as well as grenades like [Alchemist's Fire](../../items/consumables/alchemists-fire.md) and [Caustic Bulb](../../items/consumables/caustic-bulb.md).

## References

From the definition of `ArcaneAcuityGlovesCondition()` in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`:

Show code

```
function ArcaneAcuityGlovesCondition()
	return IsSmiteSpells()
	| SpellId('Target_BoomingBlade_ClassSpell')
	| IsSpellChildOrVariantFromContext('Target_BoomingBlade_ClassSpell')
	| SpellId('Target_BoomingBlade')
	| IsSpellChildOrVariantFromContext('Target_BoomingBlade')
	| SpellId('Target_EnsnaringStrike')
	| SpellId('Projectile_EnsnaringStrike')
	| IsSpellChildOrVariantFromContext('Target_EnsnaringStrike')
	| IsSpellChildOrVariantFromContext('Projectile_EnsnaringStrike')
	| SpellId('Projectile_HailOfThorns')
	| IsSpellChildOrVariantFromContext('Projectile_HailOfThorns')
	| HasStatus('FLAME_BLADE',GetActiveWeapon()) 
	| HasStatus('FLAME_BLADE_4',GetActiveWeapon())
	| HasStatus('FLAME_BLADE_6',GetActiveWeapon())
	| HasStatus('SHADOW_BLADE',GetActiveWeapon())
	| (IsSpell() & IsWeaponAttack())
end

```
