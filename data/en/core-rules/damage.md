---
id: damage
title_en: Damage
section: core-rules
source_url: https://bg3.wiki/wiki/Damage
source_revision: 417489
source_lastmod: '2026-11-23T05:26:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Damage

> For a comprehensive overview of the game's damage calculations, see [Damage mechanics](damage-mechanics.md).

**Damage** is a number which represents how deadly a threat is. When a [creature](creatures.md) *takes damage*, their current [hit point](hit-points.md) total is reduced by the amount specified.

Damage is *dealt* with [attacks](attacks.md) and other harmful [actions](actions.md), as well as by a variety of [conditions](conditions.md).

## Damage rolls

> This section is an excerpt from [Dice rolls § Damage rolls](dice-rolls.md).[edit]

The base damage dealt by a [weapon](../equipment/weapons/weapons.md), [spell](../spells/spells.md), class [action](resources.md), or [condition](conditions.md) is usually determined by a damage roll. Damage rolls always have an associated [damage type](damage.md) that is given in dice notation, e.g., 1d4 [Piercing](damage-types/piercing.md) or 2d6 [Fire](damage-types/fire.md).

### Damage modifiers

Modifiers added to damage rolls are only added *once* per source, even if multiple dice are rolled.

Whether an ability score modifier is added to a damage roll depends on the attack:

- When making weapon attacks, the attacking creature usually adds the same ability score modifier to both the attack roll and damage roll.
- Ability score modifiers are not normally added to damage rolls for spells and spell attacks, unless specifically enabled by a feature such as [Agonising Blast](../features/passive/agonising-blast.md). Though not stated in the spell's description, [Shadow Blade](../spells/level-2/shadow-blade.md) adds the higher of the caster's Strength or Dexterity modifiers to its damage when making weapon attacks, in contrast to [Flame Blade](../spells/level-2/flame-blade.md).

Proficiency bonuses are not added to damage rolls unless the attack being used states otherwise, such as [Shadowsoaked Blow](../features/actions/shadowsoaked-blow.md), or if enabled by a feature, such as [Hexblade's Curse](../features/actions/hexblades-curse.md).

#### Example

A successful attack with a [dagger](../equipment/other/daggers.md) does a base of 1d4 [Piercing](damage-types/piercing.md) damage. This means a single four-sided die is rolled to determine the damage, for a total of 1 to 4 Piercing damage. Most weapons use a single damage die, but some weapons use two: a successful attack with a [greatsword](../equipment/other/greatswords.md) does 2d6 [Slashing](damage-types/slashing.md) damage, rolling two six-sided dice for a total of 2 to 12 Slashing damage. Damaging spells typically roll more dice, for example, a creature caught in a [Fireball](../spells/level-3/fireball.md) takes 8d6 [Fire](damage-types/fire.md) damage, though a successful [saving throw](saving-throws.md) can reduce it to half.

### Attacks

Generally, to damage a target when making an attack, attackers must first succeed on an attack roll. Attack rolls are rolled against the target's [AC](armour-class.md). If the roll is greater than or equal to the target's AC, the attack is a *hit*, and the attacker then rolls for damage. If the result is less than the target's AC, the attack is a *miss*, and no damage is rolled. However, in some instances, damage is dealt even on a miss (e.g., [Tenacity](../features/passive/tenacity.md)) or damage is applied from other sources related to the attack (e.g., areas of effect, such as an [Arrow of Fire](../items/consumables/arrow-of-fire.md)).

#### Attack roll modifiers

> This section is an excerpt from [Dice rolls § Attack roll modifiers](dice-rolls.md).[edit]

Attack rolls are always made using an associated ability:

- Unarmed attacks, melee weapon attacks, and thrown weapon attacks generally add the attacking creature's [Strength](abilities/strength.md) modifier.
- Attacks made with ranged weapons add the creature's [Dexterity](abilities/dexterity.md) modifier.
- Attacks from weapons with the [Finesse](../equipment/weapon-properties/finesse.md) property or [monk](../classes/monk.md) weapons and unarmed attacks from creatures with [Martial Arts: Dextrous Attacks](../features/passive/martial-arts-dextrous-attacks.md), add either the attacker's Strength or Dexterity modifier, whichever is higher.
- Spell attacks add the caster's [spellcasting ability modifier](../spells/spells.md), generally determined by their [class](../classes/classes.md).

Spell attacks, unarmed attacks, and attacks with weapons that the attacker is proficient with also add their [proficiency](proficiency.md) bonus. Certain attacks add extra modifiers as well:

- If the attacker is using an [enchanted](enchantment.md) weapon, the enchantment value is added, from +1 to +3.
- According to [high ground rules](high-ground-rules.md), attacking from at least 2.5 m (8 ft) above applies a +2 bonus to the attack roll, while attacking from at least 2.5 m (8 ft) below applies a -2 penalty.

Attack rolls are also modified by:

- [Class](../classes/classes.md) [Features](features.md) - e.g., [Archery](../features/passive/archery.md)
- [Coatings](../items/consumables/coatings.md) - e.g., [Diluted Oil of Sharpness](../items/consumables/diluted-oil-of-sharpness.md)
- [Conditions](conditions.md) - e.g., [Lightning Charges](../conditions/lightning-charges.md)
- [Feats](../feats/feats.md) - e.g., [Sharpshooter](../feats/feats.md)
- [Items](../items/items.md) - e.g., [Gloves of Dexterity](../equipment/handwear/gloves-of-dexterity.md)
- [Spells](../spells/spells.md) - e.g., [Bless](../spells/level-1/bless.md)

For a comprehensive list, see [list of features and items that affect attack rolls](../lists/list-of-features-and-items-that-affect-attack-rolls.md).

#### Critical hits

> This section is an excerpt from [Dice rolls § Critical hits](dice-rolls.md).[edit]

> Main article: [Critical hit](critical-hit.md)

When a creature rolls a natural 20 on an attack roll, the attack is a critical hit. Critical hits automatically land regardless of the target's AC, and the attacker also rolls twice the normal number of dice to determine damage dealt, including additional dice such as those from [smites](../spells/other/smite.md) or [manoeuvres](../features/other/manoeuvres.md). However, some items (e.g., [Adamantine Shield](../equipment/shields/adamantine-shield.md)) grant immunity to critical hits, treating them as regular attack rolls.

Modifiers and flat bonuses (i.e., any bonus that does not involve dice) – including the creature's relevant ability score modifier – are not doubled.

Some feats, class features, and items [reduce the critical hit threshold](critical-hit.md) by 1, allowing attack rolls to land critical hits by rolling either 19 or 20. Multiple sources of this effect stack, allowing the critical hit threshold to go below 19.

If an [adamantine](../disambiguation/adamantine.md) weapon strikes an object, the hit is always critical.

## Damage types

All damage has a *damage type*, of which there are 13:

Bludgeoning, Piercing, and Slashing damage are sometimes collectively referred to as **Physical damage**. Acid, Cold, Fire, Lightning, Poison, and Thunder damage are sometimes collectively referred to as **Elemental damage**. However, other non-Physical damage types are also occasionally treated as "elemental damage" (and some of the normally included types are sometimes excluded), as seen in features such as [Crystal Skin](../conditions/crystal-skin.md), [Elemental Retort](../spells/level-5/elemental-retort.md), [Shell of Resistance](../conditions/shell-of-resistance-condition.md), and [Malfunctioning Shell of Resistance](../conditions/malfunctioning-shell-of-resistance-condition.md).

This wiki sometimes uses the term **Weapon damage** when the damage type is based on the *primary* damage type of the weapon being used. Almost all weapons, melee or ranged, deal one of the physical damage types, although there are exceptions, such as the [Ne'er Misser](../equipment/weapons/neer-misser.md). For example, after casting [Hunter's Mark](../spells/level-1/hunters-mark.md) on an enemy, an attack with most longswords deals additional Slashing damage, and an attack with most hand crossbows deals additional Piercing damage. However, an attack with the Ne'er Misser deals additional Force damage because the Ne'er Misser uses Force as its primary damage type. Another example is using [Sneak Attack](../features/actions/sneak-attack-melee.md) with a [Flame Blade](../equipment/weapons/flame-blade-weapon.md) or [Shadow Blade](../equipment/weapons/shadow-blade-weapon.md), which makes the sneak attack deal Fire or Psychic damage, respectively.

If a source of damage mixes different sizes of dice or damage types, they are listed separately with a plus sign between them, e.g., 1d8 [Piercing](damage-types/piercing.md) + 1d4 [Fire](damage-types/fire.md). Each damage type is dealt separately; see [damage mechanics](damage-mechanics.md) for more details.

### Resistance, Vulnerability and Immunity

> Main article: [Resistances](resistances.md)

A creature's [resistances](resistances.md) determine which damage types they are immune, resistant, or vulnerable to:

- Damage dealt to a creature with resistance to that damage type is *halved*.
- Damage dealt to a creature with vulnerability to that damage type is *doubled*.
- Damage dealt to a creature with immunity to that damage type is *reduced to 0*.

Resistance and vulnerability to the same type cancel each other out, but do not affect immunity.

## Damage roll mathematics

> This section is an excerpt from [Dice rolls § Damage roll mathematics](dice-rolls.md).[edit]

Due to the mathematics of dice rolls, the difference between, say, 1d8 and 2d4 is more than just the higher minimum value of 2 on the roll of 2d4. With the d8, each outcome has the same probability. One has an equal chance of getting a 5 and an 8. On the other hand, the 2d4 roll is statistically more likely to lead to a total value of 5, rather than a total value of 8. This is better explained with a table of all possible outcomes:

| + | + | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 1st roll | 1 | 2 | 3 | 4 | 5 |
| 1st roll | 2 | 3 | 4 | 5 | 6 |
| 1st roll | 3 | 4 | 5 | 6 | 7 |
| 1st roll | 4 | 5 | 6 | 7 | 8 |

Notice how often the 5 appears in the possibilities for the total value (4 out of 16 possibilities) versus how often the 8 appears (1 out of 16). This means a roll of 2d4 has a 25% chance of resulting in 5 points of damage, but only a 6.25% chance of resulting in 8 points of damage. Meanwhile, the 1d8 roll actually has a higher chance of resulting in the maximum damage value of 8, since 1 out of 8 possibilities (12.5%) result in an 8. However, the average roll of 2d4 is 5 damage, while the average roll of 1d8 is only 4.5. Therefore, 2d4 is generally more consistent in damage output and results in higher rolls in the long run.

## See also

- Category:Sources of damage
