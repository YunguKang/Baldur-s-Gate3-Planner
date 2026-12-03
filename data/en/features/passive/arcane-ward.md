---
id: arcane-ward
title_en: Arcane Ward
section: features/passive
source_url: https://bg3.wiki/wiki/Arcane_Ward
source_revision: 446530
source_lastmod: '2026-11-29T20:01:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Sources of damage reduction
uids:
- ArcaneWard
---

# Arcane Ward

**Arcane Ward** is a passive feature of the [Abjuration School](../../classes/subclasses/abjuration-school.md) Wizard. Upon casting an Abjuration spell,*[See: Bugs]* gain a charge in Arcane Ward which blocks incoming damage. Each time damage is taken, it is reduced by the charge count and the charge count decreases by one.

## Description

The residual magic of your spells forms a ward around you that protects you from harm.

Each time you cast an Abjuration spell, the intensity of the ward increases by the amount of the spell's Level, up to a maximum of 2x your Wizard level.<br>Each time you take damage, the ward blocks an amount of damage equal to its intensity, and its intensity decreases by 1.<br>After each [Long Rest](../../core-rules/resting.md), the ward's intensity resets, and becomes the same as your Wizard level.

## Technical details

UID

`ArcaneWard`

Property flags: Highlighted

Stats functor context: `OnCreate`, `OnLongRest`

## Condition: Arcane Ward

**[Arcane Ward](../../conditions/arcane-ward-condition.md)**

- Your Arcane Ward blocks damage equal to its charges and then loses 1 charge. Casting [Abjuration spells](../../lists/abjuration.md) will add charges equal to the level of the spell.

## How to learn

Classes:

- Class level 2: [Abjuration School](../../classes/subclasses/abjuration-school.md)

## Notes

- Casting an Abjuration spell restores Arcane Ward charges even if the spell fails, which is possible with spells like [Counterspell](../../spells/level-3/counterspell.md) or [Banishment](../../spells/level-4/banishment.md).
- Upcasting Abjuration spells results in more Arcane Ward charges being added, with the exception of [Counterspell](../../spells/level-3/counterspell.md).*[See: Bugs]*
- Arcane Ward gains charges from *any* Abjuration spell (except [Shield](../../spells/level-1/shield-spell.md)),*[See: Bugs]* including spells cast via scrolls and items. This includes:
  - Non-wizard Abjuration spells (e.g., [Sanctuary](../../spells/level-1/sanctuary.md) and [Armour of Agathys](../../spells/level-1/armour-of-agathys.md)).
  - Spells cast from items, like [True Love's Embrace](../../equipment/rings/true-loves-embrace.md), which allows the wearer to cast [Warding Bond](../../spells/level-2/warding-bond.md) when the matching [True Love's Caress](../../equipment/rings/true-loves-caress.md) ring is worn by an ally.
  - [Protection from Missiles](../../spells/level-2/protection-from-missiles.md), a 2nd-level Abjuration spell only accessible by equipping [Abdel's Trusted Shield](../../equipment/shields/abdels-trusted-shield.md) or the [Cindersnap Gloves](../../equipment/handwear/cindersnap-gloves.md).
  - [Mage Armour](../../spells/level-1/mage-armour.md) cast through a [warlock's](../../classes/warlock.md) [Armour of Shadows](armour-of-shadows.md) Eldritch Invocation, which recharges 1 Arcane Ward. This can even be done repeatedly to charge the ward up to its maximum level without expending any spell slots. However, it is necessary to equip and unequip armour between each casting, making it a slow process.

## Bugs

- The maximum damage reduction from Arcane Ward is always 20, even for a level 11 or 12 Abjuration Wizard with 21-24 charges of Arcane Ward.
- Despite being an Abjuration spell and consuming a spell slot, [Shield](../../spells/level-1/shield-spell.md) does not grant Arcane Ward charges.
- [Counterspell](../../spells/level-3/counterspell.md) always restores 3 charges, even if upcast.
- Because Arcane Ward is implemented as a condition with a duration, it counts as a condition being applied by the spell cast to charge it. This means that if [Metamagic: Extended Spell](metamagic-extended-spell.md) – which doubles the duration of any condition applied by the spell – is used when casting an Abjuration spell, Arcane Ward's charge count is *also* doubled. This doubling occurs *after* the cap equal to twice the wizard's class level is applied, meaning that this can be exploited to gain charges up to *four* times the class level.
  - For example, a Sorcerer 2/Wizard 5 with 7 charges of Arcane Ward casting [Banishment](../../spells/level-4/banishment.md) should be capped at 10 charges, but ends up with 20 charges if Extended Spell is used.
  - However, when Arcane Ward is overcharged in this way, casting any Abjuration spell that would normally charge it *without* using Extended Spell forces it to be capped again at twice the wizard's class level.
  - This can be used with most limited-duration Abjuration spells, such as [Banishment](../../spells/level-4/banishment.md), [Sanctuary](../../spells/level-1/sanctuary.md), or [Arcane Lock](../../spells/level-2/arcane-lock.md). However, [Glyph of Warding: Sleep](../../spells/level-3/glyph-of-warding-sleep.md) cannot be used for this purpose, as the warding trap has no duration limit (despite the tooltip describing it as a 4-turn duration).
- There is a second bug with [Metamagic: Extended Spell](metamagic-extended-spell.md), which can be used to acquire infinite Arcane Ward charges, as explained in [this Reddit post](https://old.reddit.com/r/BG3Builds/comments/1oofgsh/arcane_ward_explot). To do this, a wizard must have at least 3 charges of Arcane Ward, then if a sorcerer casts a spell which creates a damaging surface or cloud (e.g., [Chromatic Orb: Fire](../../spells/level-1/chromatic-orb-fire.md), [Spike Growth](../../spells/level-2/spike-growth.md), or [Cloudkill](../../spells/level-5/cloudkill.md)) and then toggles Extended Spell, if the wizard takes damage from the spell, each time they take damage, the number of charges decreases by 1 as usual, but then doubles. This is because each time damage is taken, the Arcane Ward condition is reapplied with one fewer charge and the source of the condition is considered the source of the damage taken. This means that Arcane Ward becomes a condition with a duration (because its charges are represented as "turns remaining") applied by a spell cast by a sorcerer currently using Extended Spell, which causes the duration to double.
  - This bug works whether the spells are cast by the wizard themselves, multiclassed with sorcerer, or by a sorcerer party member.
  - Surfaces which cause damage immediately, such as Spike Growth, charge Arcane Ward much faster than surfaces which cause damage at the end of each turn, like a [Fire](../../core-rules/surfaces/fire-surface.md) surface.
  - This doubling effect allows a wizard to amass Arcane Ward charges up to 2,147,483,647, the maximum possible value of a [32-bit signed integer](https://en.wikipedia.org/wiki/32-bit_integer), at which point it is sometimes possible to cause an [integer overflow](https://en.wikipedia.org/wiki/integer_overflow) by exceeding 2,147,483,647 charges of Arcane Ward and end up with a negative amount of charges.
    - With negative Arcane Ward charges, the amount of charges no longer changes from taking damage, and the ward acts as though it has 1 charge, negating only 1 damage.
  - Casting an Abjuration spell resets the ward back to its standard limit.
  - This bug does not require using surfaces or clouds. Any sorcerer who uses a damaging spell (which can be affected by Extended Spell) on an Abjuration Wizard while Extended Spell is toggled triggers the bug, but anything other than surface or cloud spells is highly inefficient, as it quickly uses up [Sorcery Points](../../core-rules/sorcery-point.md).
- When a wizard has zero Arcane Ward charges, many actions restore as many charges as the character's wizard level, as seen on this [Reddit post](https://www.reddit.com/r/BG3Builds/comments/1mc8d4l/comment/n5sea6e). Some examples:
  - Casting certain spells, e.g., [Booming Blade](../../spells/level-0/booming-blade.md), [True Strike](../../spells/level-0/true-strike.md), [Fire Shield](../../spells/level-4/fire-shield.md), or [Hex](../../spells/level-1/hex.md).
  - Equipping certain items that apply a condition, e.g., [Shar's Spear of Evening](../../equipment/weapons/shars-spear-of-evening.md) or [Nyrulna](../../equipment/weapons/nyrulna.md). This includes automatically re-equipping these weapons after throwing them.
  - Receiving certain conditions, e.g., [Lightning Charges](../../conditions/lightning-charges.md), [Force Conduit](../../conditions/force-conduit.md), [Heat](../../conditions/heat.md), or [Arcane Acuity](../../conditions/arcane-acuity.md).
  - Certain [class actions](../../core-rules/actions.md), e.g., barbarian's [Rage](../actions/rage.md), Eldritch Knight's [War Magic](war-magic.md), or War Cleric's [War Priest](war-priest.md).
- When a wizard using Arcane Ward attacks a target, and that target reacts by casting the wizard version of the [Shield](../../spells/level-1/shield-spell.md) spell, the attacker immediately loses all of their Arcane Ward charges.
