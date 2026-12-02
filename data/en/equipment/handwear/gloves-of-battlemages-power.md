---
id: gloves-of-battlemages-power
title_en: Gloves of Battlemage's Power
section: equipment/handwear
source_url: https://bg3.wiki/wiki/Gloves_of_Battlemage's_Power
source_revision: 437973
source_lastmod: '2026-11-10T20:58:25Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Equipment pages with galleries
- Bugs
- Gloves
- Rare items
- Gish (hybrid) set
uids:
- MAG_Gish_ArcaneAcuity_Gloves
- 15381544-e616-46e6-a881-0af793971863
- MAG_Gish_ArcaneAcuity_Gloves
- ARM_Gloves_Metal_I
---

# Gloves of Battlemage's Power

Gloves of Battlemage's Power is a rare pair of [Gloves](https://bg3.wiki/wiki/Handwear). They allow the wearer to gain [Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity_(condition)) whenever they hit a target with a spell or cantrip that uses a weapon.

Bands of blue light snap and contract when the gloved fingertips are pressed together - evidence of the arcane polarity linking them.

## Properties

- [Gloves](https://bg3.wiki/wiki/Gloves)
- Rarity: Rare
- Weight: 0.5 kg (1 lb)
- Price: 290 gp
- UID `MAG_Gish_ArcaneAcuity_Gloves` UUID `15381544-e616-46e6-a881-0af793971863` Stats `MAG_Gish_ArcaneAcuity_Gloves` File `ARM_Gloves_Metal_I`

### Special

The wearer of this item gains:

- [Strength](https://bg3.wiki/wiki/Strength) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) +1

- **[Battlemage's Power](https://bg3.wiki/wiki/Battlemage%27s_Power)**: When you hit a target with a spell or cantrip that uses a weapon, you gain [Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity_(condition)).

## Condition: Arcane Acuity

**[Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity)**

- Affected entity has a +1 bonus to its spell [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and spell [Difficulty Class](https://bg3.wiki/wiki/Spell_save_DC) for each remaining turn.
- Reduce the duration by 2 each time the entity takes damage.

## Where to find

- [Reithwin Tollhouse](https://bg3.wiki/wiki/Reithwin_Tollhouse) X: -84 Y: -88: in a locked opulent chest on the second floor in the room with two locked doors

## Notes

- DC 10 [Sleight of Hand](https://bg3.wiki/wiki/Sleight_of_Hand) [Check](https://bg3.wiki/wiki/Ability_check) can be used to unlock the chest that contains these gloves.
- These Gloves' functions were redesigned in Patch 8.

*Notes included from [Battlemage's Power](https://bg3.wiki/wiki/Battlemage%27s_Power):*

- The spells that can trigger this effect are:
  - Any [smite](https://bg3.wiki/wiki/Smite) spell (and also [Divine Smite](https://bg3.wiki/wiki/Divine_Smite)). Casting a smite spell and then reacting with Divine Smite will trigger Battlemage's Power twice.
  - [Booming Blade](https://bg3.wiki/wiki/Booming_Blade)
  - [Ensnaring Strike (Melee)](https://bg3.wiki/wiki/Ensnaring_Strike_(Melee)) and [Ensnaring Strike (Ranged)](https://bg3.wiki/wiki/Ensnaring_Strike_(Ranged))
  - [Hail of Thorns](https://bg3.wiki/wiki/Hail_of_Thorns)
  - Any damage dealt while wielding a normal, non-permanent [Flame Blade](https://bg3.wiki/wiki/Flame_Blade) in the main hand. The damage can be from any source such as weapon attacks, spell damage (including each dart from [Magic Missile](https://bg3.wiki/wiki/Magic_Missile)), or even damage from status effects like [Burning](https://bg3.wiki/wiki/Burning_(condition)). Battlemage's Power does not trigger if the conjured weapon is in the off-hand, even if attacking with the conjured weapon.
  - Weapon attacks with [Shadow Blade (weapon)](https://bg3.wiki/wiki/Shadow_Blade_(weapon))

## Bugs

*Bugs included from [Battlemage's Power](https://bg3.wiki/wiki/Battlemage%27s_Power):*

- The reader is advised that Battlemage's Power appears to have some of the most complex and unintuitive behaviour in the game, making it difficult to distinguish what is actually a bug.
  - Any damage dealt while wielding a normal, non-permanent Flame Blade in the main hand triggers Battlemage's Power. The damage can be from any source such as weapon attacks, spell damage (including each dart from [Magic Missile](https://bg3.wiki/wiki/Magic_Missile) and each blast from [Eldritch Blast](https://bg3.wiki/wiki/Eldritch_Blast)), or even damage from status effects like [Burning](https://bg3.wiki/wiki/Burning_(condition)). Battlemage's Power does not trigger if the conjured weapons are in the off-hand, even if attacking with the conjured weapon. This only works with a normal, temporary Flame Blade summoned by the corresponding spell and not with a permanent Flame Blade acquired through [hireling exploit](https://bg3.wiki/wiki/Flame_Blade#Bugs). This effect also used to work while wielding a Shadow Blade in the main hand, but this was removed in a hotfix after Patch 8.
  - Battlemage's Power does not function with the [Mephistopheles Tiefling](https://bg3.wiki/wiki/Mephistopheles_Tiefling) version of Flame Blade, as this version has a different condition applied to it which is not listed in the `ArcaneAcuityGlovesCondition().khn` script.
  - [Throwing](https://bg3.wiki/wiki/Throw) [Healing Potions](https://bg3.wiki/wiki/Potions#Healing_Potions) and [Grenades](https://bg3.wiki/wiki/Grenades) triggers Battlemage's Power, even without hitting any target.
  - Reaction Smites provide acuity if and only if the triggering attack provided acuity. If the source attack does trigger Battlemage's Power, reaction smite triggers them a second time, for a total of +4 Acuity.
  - All of the following provide Acuity:
    - Persistent AoE spell effects like [Cloudkill](https://bg3.wiki/wiki/Cloudkill) and [Wall of Fire](https://bg3.wiki/wiki/Wall_of_Fire)
    - Every status in the game which deals damage attributed to the wearer triggers Battlemage's Power. For example, [Burning](https://bg3.wiki/wiki/Burning_(condition)) and [Electrocuted](https://bg3.wiki/wiki/Electrocuted_(condition)).
    - Fall damage caused by the wearer
    - Some miscellaneous effects like the [Holy Lance Helm](https://bg3.wiki/wiki/Holy_Lance_Helm)
  - Retaliation effects do not trigger Battlemage's Power.
    - This includes `onHit` effects such as [Armour of Agathys](https://bg3.wiki/wiki/Armour_of_Agathys) and [Fire Shield](https://bg3.wiki/wiki/Fire_Shield); `onDamage` effects such as [Fleshmelter Cloak](https://bg3.wiki/wiki/Fleshmelter_Cloak); and `onMiss` effects such as [Shield of Scorching Reprisal](https://bg3.wiki/wiki/Shield_of_Scorching_Reprisal).
  - Battlemage's Power is meant to have a `OncePerAttack` restriction, meaning they should only provide Acuity once per damaging event. However, the OncePerAttack limit gets reset every time the player character performs any effect which targets any in-game entity, whether that entity is an enemy, an ally, or the wearer themself.
    - This includes regular attacks as well as self-target abilities like [Dash](https://bg3.wiki/wiki/Dash) and [Rage](https://bg3.wiki/wiki/Rage).
    - This also includes effects the game considers an "attack" (due to underlying code) such as: using the Perform action (including in combat), speaking with the [Sentient Amulet](https://bg3.wiki/wiki/Sentient_Amulet) (including in combat), targeting someone with the ability check version of [Bend Luck](https://bg3.wiki/wiki/Bend_Luck), and provoking an attack of opportunity (though if the wearer takes damage from it, they lose 2 Acuity).
  - Explosions also reset the gloves' once per attack limit. This includes the AOE "explosions" from [Hamarhraft](https://bg3.wiki/wiki/Hamarhraft) and [Luminous Armour](https://bg3.wiki/wiki/Luminous_Armour) as well as grenades like [Alchemist's Fire](https://bg3.wiki/wiki/Alchemist%27s_Fire) and [Caustic Bulb](https://bg3.wiki/wiki/Caustic_Bulb).
