---
id: attacks
title_en: Attacks
section: core-rules
source_url: https://bg3.wiki/wiki/Attacks
source_revision: 416178
source_lastmod: '2026-11-26T20:56:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Attacks

> "Attack" redirects here. For melee Attack, see [Main Hand Attack](https://bg3.wiki/wiki/Main_Hand_Attack). For ranged Attack, see [Ranged Attack](../features/actions/ranged-attack.md). For melee bonus Attack, see [Off-Hand Attack (Melee)](https://bg3.wiki/wiki/Off-Hand_Attack_(Melee)). For ranged bonus Attack, see [Off-Hand Attack (Ranged)](https://bg3.wiki/wiki/Off-Hand_Attack_(Ranged)). For other uses, see [Attack (disambiguation)](https://bg3.wiki/wiki/Attack_(disambiguation)).

**Attacks** are attempts by a [creature](creatures.md) at hitting a target, usually with a [weapon](https://bg3.wiki/wiki/Weapon) or a [spell](../spells/spells.md).

The outcome of an attempted attack is determined by the attacker making an **attack roll** against the target's [AC](armour-class.md). If the attempt is successful, the attack may deal [damage](damage.md) and / or inflict a [condition](conditions.md).

Attacks can be made by taking an **Attack action**, as well by taking any [action](actions.md) that requires the attacker to make an attack roll.

**Spell attacks** are attack rolls made as part of casting a [spell](../spells/spells.md).

**Result = d20 + Ability score modifier + Proficiency bonus**

## Attack rolls

> This section is an excerpt from [Dice rolls § Attack rolls](dice-rolls.md).[edit]

Creatures make attack rolls when they attack a target, usually with a [weapon](https://bg3.wiki/wiki/Weapon) or a [spell](https://bg3.wiki/wiki/Spell).

If the result of the attack roll is equal to or higher than the target's AC, the attack hits, and the attacker rolls for damage, unless prevented by [immunity](https://bg3.wiki/wiki/Immunity) or another feature. If the result is lower than the target's AC, the attack misses unless it is a [critical hit](critical-hit.md).

### Attack roll modifiers

Attack rolls are always made using an associated ability:

- Unarmed attacks, melee weapon attacks, and thrown weapon attacks generally add the attacking creature's [Strength](abilities/strength.md) modifier.
- Attacks made with ranged weapons add the creature's [Dexterity](abilities/dexterity.md) modifier.
- Attacks from weapons with the [Finesse](../unsorted/finesse.md) property or [monk](../classes/monk.md) weapons and unarmed attacks from creatures with [Martial Arts: Dextrous Attacks](https://bg3.wiki/wiki/Martial_Arts:_Dextrous_Attacks), add either the attacker's Strength or Dexterity modifier, whichever is higher.
- Spell attacks add the caster's [spellcasting ability modifier](../spells/spells.md), generally determined by their [class](https://bg3.wiki/wiki/Class).

Spell attacks, unarmed attacks, and attacks with weapons that the attacker is proficient with also add their [proficiency](proficiency.md) bonus. Certain attacks add extra modifiers as well:

- If the attacker is using an [enchanted](https://bg3.wiki/wiki/Enchantment) weapon, the enchantment value is added, from +1 to +3.
- According to [high ground rules](high-ground-rules.md), attacking from at least 2.5 m (8 ft) above applies a +2 bonus to the attack roll, while attacking from at least 2.5 m (8 ft) below applies a -2 penalty.

Attack rolls are also modified by:

- [Class](https://bg3.wiki/wiki/Class) [Features](features.md) - e.g., [Archery](https://bg3.wiki/wiki/Archery)
- [Coatings](../items/consumables/coatings.md) - e.g., [Diluted Oil of Sharpness](https://bg3.wiki/wiki/Diluted_Oil_of_Sharpness)
- [Conditions](conditions.md) - e.g., [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges)
- [Feats](../feats/feats.md) - e.g., [Sharpshooter](https://bg3.wiki/wiki/Sharpshooter)
- [Items](../items/items.md) - e.g., [Gloves of Dexterity](https://bg3.wiki/wiki/Gloves_of_Dexterity)
- [Spells](../spells/spells.md) - e.g., [Bless](https://bg3.wiki/wiki/Bless)

For a comprehensive list, see [list of features and items that affect attack rolls](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_attack_rolls).

### Critical hits

> Main article: [Critical hit](critical-hit.md)

When a creature rolls a natural 20 on an attack roll, the attack is a critical hit. Critical hits automatically land regardless of the target's AC, and the attacker also rolls twice the normal number of dice to determine damage dealt, including additional dice such as those from [smites](https://bg3.wiki/wiki/Smite) or [manoeuvres](https://bg3.wiki/wiki/Manoeuvres). However, some items (e.g., [Adamantine Shield](https://bg3.wiki/wiki/Adamantine_Shield)) grant immunity to critical hits, treating them as regular attack rolls.

Modifiers and flat bonuses (i.e., any bonus that does not involve dice) – including the creature's relevant ability score modifier – are not doubled.

Some feats, class features, and items [reduce the critical hit threshold](https://bg3.wiki/wiki/Critical_Hit_threshold_reduction) by 1, allowing attack rolls to land critical hits by rolling either 19 or 20. Multiple sources of this effect stack, allowing the critical hit threshold to go below 19.

If an [adamantine](https://bg3.wiki/wiki/Adamantine) weapon strikes an object, the hit is always critical.

### Critical misses

When a creature rolls a natural 1 on an attack roll, the attack is a critical miss.[1][2] Critical misses automatically fail regardless of the target's AC or attack roll modifiers.

### Armour Class

Armour Class (AC) is a measurement of how difficult a creature is to hit with an attack. In order to successfully hit a creature, the results of an attack roll must be equal to or greater than the target's Armour Class. AC can be increased by equipping [armour](../equipment/armour/armour.md) and [shields](https://bg3.wiki/wiki/Shields), by selecting certain [feats](../feats/feats.md) when levelling up, or by utilising certain [spells](../spells/spells.md).

#### Base formula

The formula which determines AC when not wearing armour is:

- 10 + Dexterity modifier + shield bonus + other bonuses and penalties

If armour is equipped, then its AC value will be used instead of 10. The AC bonus from Dexterity is typically capped at +2 when wearing medium armour,[3][4] and is removed entirely when wearing heavy armour.

Most [shields](https://bg3.wiki/wiki/Shields) grant +2 AC, though some rare ones grant +3 AC.

Other bonuses include things like the [Defence](../features/passive/defence.md) fighting style, which grants +1 AC while wearing armour, and the [Cloak of Protection](https://bg3.wiki/wiki/Cloak_of_Protection), which grants +1 AC at all times. AC bonuses stack with each other.

#### Other formulas

Unlike bonuses to AC, which all stack with each other, some spells and features grant a creature a new base formula with which to determine AC when not wearing armour. Only one of these formulas can be active at a time, and if a creature has access to multiple, then it uses whichever results in the highest AC at the given time. Any piece of equipment tagged Light Armour, Medium Armour, or Heavy Armour impedes the use of any of these formulas when equipped, even if it provides no AC value itself.

[Mage Armour](https://bg3.wiki/wiki/Mage_Armour) and [Draconic Resilience](https://bg3.wiki/wiki/Draconic_Resilience):

- 13 + Dexterity modifier + shield bonus + other bonuses and penalties

[Unarmoured Defence (Barbarian)](https://bg3.wiki/wiki/Unarmoured_Defence_(Barbarian)):

- 10 + Constitution modifier + Dexterity modifier + shield bonus + other bonuses and penalties

[Unarmoured Defence (Monk)](https://bg3.wiki/wiki/Unarmoured_Defence_(Monk)):

- 10 + Wisdom modifier + Dexterity modifier + other bonuses and penalties

The spell [Barkskin](https://bg3.wiki/wiki/Barkskin) sets the affected creature's AC to 16 if they would otherwise have less. It is not impeded by wearing armour.

## Modifiers

### Weapons

Melee and ranged weapon attacks use Strength or Dexterity, depending on the weapon: usually Strength for melee weapons and Dexterity for ranged weapons. The exceptions to this rule are [Finesse](../unsorted/finesse.md) weapons, which automatically select Strength or Dexterity, whichever score is higher; and [Thrown](../unsorted/thrown.md) weapons, which use Strength for both melee and ranged attacks. If a weapon is both Finesse and Thrown, and is used to make a ranged attack (i.e. thrown), it uses Strength for the attack roll, but the higher of Strength and Dexterity for the damage roll. This is likely a developer oversight, as it [deviates](d-and-d-5e-rule-changes.md) from standard 5e rules.

Some examples, to make the possible combinations of Finesse and Thrown easier to understand:

- Using a [Maul](https://bg3.wiki/wiki/Maul) for a melee attack always uses Strength.
- Using a [Rapier](https://bg3.wiki/wiki/Rapier) (Finesse) for a melee attack uses Strength or Dexterity; whichever the attacking creature has a higher score in.
- Shooting a [Longbow](https://bg3.wiki/wiki/Longbow) for a ranged attack always uses Dexterity.
- Throwing a [Handaxe](https://bg3.wiki/wiki/Handaxe) (Thrown) for a ranged attack uses Strength.
- Throwing a [Dagger](https://bg3.wiki/wiki/Dagger) (Finesse & Thrown) for a ranged attack uses Strength for the attack roll, but Strength or Dexterity for the damage roll (whichever the attacking creature has a higher score in).

### Spells

For spells, the Ability Score used for the Modifier depends on the class of the caster:

| [Intelligence](abilities/intelligence.md) | [Wisdom](abilities/wisdom.md) | [Charisma](abilities/charisma.md) |
|---|---|---|
| [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster)<br> [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)<br> [Wizard](../classes/wizard.md)<br> | [Cleric](../classes/cleric.md)<br> [Druid](../classes/druid.md)<br> [Monk](../classes/monk.md)<br> [Ranger](../classes/ranger.md)<br> | [Barbarian](../classes/barbarian.md)<br> [Bard](../classes/bard.md)<br> [Paladin](../classes/paladin.md)<br> [Sorcerer](../classes/sorcerer.md)<br> [Warlock](../classes/warlock.md)<br> |

In Baldur's Gate 3, the same ability modifiers apply when casting a spell from a [Scroll](../items/consumables/scrolls.md), even when the spell being cast is not normally available to your class. For instance, a [Sorcerer](../classes/sorcerer.md) casting [Guiding Bolt](https://bg3.wiki/wiki/Guiding_Bolt) (a [Cleric](../classes/cleric.md)-only spell) from a scroll adds its [Charisma](abilities/charisma.md) modifier to the Attack Roll of the spell.

#### Value of the Modifier

Whichever Ability Score ends up being used, the bonus or penalty value is based on this table, depending on how high the used Ability Score is:

| Ability score | Modifier value |  | Ability score | Modifier value |
|---|---|---|---|---|
| 1 | -5 |  | 16-17 | +3 |
| 2-3 | -4 |  | 18-19 | +4 |
| 4-5 | -3 |  | 20-21 | +5 |
| 6-7 | -2 |  | 22-23 | +6 |
| 8-9 | -1 |  | 24-25 | +7 |
| 10-11 | +0 |  | 26-27 | +8 |
| 12-13 | +1 |  | 28-29 | +9 |
| 14-15 | +2 |  | 30 | +10 |

### Proficiency Bonus

The attacking creature's [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus) is added to the result of the roll if the creature has the correct kind of [Proficiency](proficiency.md) for the attack it is making.

For [weapon](../equipment/weapons/weapons.md) attacks, the creature must have proficiency with the weapon it is using to make the attack. For spell attacks, every creature is automatically proficient.

The value of the bonus depends on the attacking creature's Level:

| Level | Proficiency Bonus |
|---|---|
| 1 to 4 | + 2 |
| 5 to 8 | + 3 |
| 9 to 12 | + 4 |

## See Also

- [List of features and items that affect attack rolls](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_attack_rolls)
- [List of sources of advantage and disadvantage on attack rolls](../lists/list-of-sources-of-advantage-and-disadvantage-on-attack-rolls.md)

## Notes and references

1. ↑ [Halfling Luck](https://bg3.wiki/wiki/Halfling_Luck) allows the first instance of almost all natural 1 rolls to be re-rolled. While another 1 can be rolled again, this is rare, thus allowing this racial feat to negate most critical failures.
2. ↑ When on the [Nautiloid](https://bg3.wiki/wiki/Nautiloid), party members and their summons cannot critically miss.
3. ↑ The [Medium Armour Master](https://bg3.wiki/wiki/Medium_Armour_Master_(feat)) feat increases the cap from +2 to +3.
4. ↑ Four rare medium armours have the [Exotic Material](https://bg3.wiki/wiki/Exotic_Material) passive, which allows the wearer to add their full Dexterity modifier to AC: [Armour of Agility](https://bg3.wiki/wiki/Armour_of_Agility), [Sharpened Snare Cuirass](https://bg3.wiki/wiki/Sharpened_Snare_Cuirass), [Unwanted Masterwork Scalemail](https://bg3.wiki/wiki/Unwanted_Masterwork_Scalemail), and [Yuan-Ti Scale Mail](https://bg3.wiki/wiki/Yuan-Ti_Scale_Mail).
