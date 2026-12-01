---
id: dice-rolls
title_en: Dice rolls
section: core-rules
source_url: https://bg3.wiki/wiki/Dice_rolls
source_revision: 441478
source_lastmod: '2026-11-29T23:33:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Dice rolls

**Dice rolls** are a central game mechanic in *Baldur's Gate 3*. When the player character attempts most actions, a roll helps resolve the outcome based on the relevant DC or AC and any modifiers for the acting character. Player choices decide the approach, while a roll determines the end result, such as whether an ability check succeeds, an attack hits, or how much damage is dealt.

## Dice notation

Dice are notated with a

d

followed by the number of sides on that specific die:

- d4
- d6
- d8
- d10
- d12
- d20

The number of dice to be rolled is notated immediately before the *d*. Any applicable modifiers to the roll are given as an addition (for a bonus) or subtraction (for a penalty) after the dice notation. For example, when a single twenty-sided die is rolled with no modifiers, it is notated as 1d20. When two six-sided dice are rolled with a modifier of +3, the roll is notated as 2d6+3.

The range of potential results is often given in parentheses, especially for damage rolls. For example, a single dart from a [Magic Missile](../spells/level-1/magic-missile.md) spell does 1d4+1 (2-5) Force damage. This means rolling 1d4 and adding 1 to the result, giving a possible total of 2 to 5 points of damage. Note that when rolling multiple dice, not all numbers in the range are equally likely outcomes, as explained under damage roll mathematics.

In some instances (such as attack rolls), the game displays a percentage denoting the chance of success, calculated from modifiers and other factors as explained in this article. A check with a Difficulty Class of 15 and a roll of 1d20+4 (ranging from 5 to 24) shows a 50% chance of success (rolls from 11 to 20 yielding a minimum of 15).

## Modifiers

A number of modifiers are potentially added to dice rolls. Modifiers are either bonuses which add to the result or penalties which subtract from it. A roll may have bonuses and penalties from multiple sources; in such cases, they are added together and expressed as a single modifier. For example, a d20 roll with a bonus of +5 and a penalty of -2 is expressed as 1d20+3.

- ***Ability score modifiers***: Most rolls have an associated [ability](abilities.md), and creatures add their corresponding ability score modifier to the outcome of their rolls. Some features change what modifier is used for a particular type of roll. For example, the spell [Shillelagh](../spells/level-0/shillelagh.md) has the caster add their spellcasting ability modifier to their attack and damage rolls with the weapon it is cast upon, instead of Strength or Dexterity.
- ***Proficiency bonus***: Creatures add their proficiency bonus to any attack rolls, ability checks, or saving throws that they make using weapons, skills, or saves they are proficient in. Proficiency bonus is also added to all spell attack rolls.
- ***Additional modifiers***: Some features and [conditions](conditions.md) add additional modifiers to the results of rolls. For example, [Guidance](../spells/level-0/guidance.md) adds 1d4 to the result of ability checks made by the recipient.

## d20 rolls

Whenever a creature attempts an action that has a chance of failure, it rolls a d20 against a target number to determine whether the attempt will succeed or fail, and then adds any applicable modifiers. If the result is equal to or exceeds the target number, the attempt is successful. If the result is lower than the target number (or for some rolls, if the unmodified dice roll is 1), the attempt fails.

These attempts are categorised as attack rolls – rolled against the target's [Armour Class](armour-class.md) (AC), ability checks – rolled against the check's Difficulty Class (DC), or saving throws – rolled against a save DC. In general, most d20 rolls follow a similar formula:

d20 + ability score modifier + proficiency bonus (if proficient) + other modifiers

- ***Attack rolls***: When a creature attacks a target, it makes an attack roll against the target's AC to determine whether the attack is a hit or a miss. The weapon they are using (or lack thereof) determines the ability score modifier used, normally Strength or Dexterity.[1] If the attack is a hit, the attacker rolls for damage. Creatures usually make attacks with their equipped [weapon](https://bg3.wiki/wiki/Weapon), but some [spells](../spells/spells.md) – such as [Eldritch Blast](../spells/level-0/eldritch-blast.md) – require the caster to make spell attack rolls; a spell attack functions similarly to a weapon attack, but uses the caster's spellcasting ability to determine the ability score modifier.
- ***Saving throws***: Traps, spells, conditions, and other sources of harm may allow a creature the chance to avoid or reduce their effects, known as a saving throw or save. To attempt a save, a creature rolls a d20 against a target save DC. The ability associated with the saving throw is determined by the type of harm caused by the source. For a physical threat that must be avoided, a Dexterity saving throw is made. For a poisonous effect, a Constitution saving throw is made. For a magical or non-corporeal effect, the saving throw may be Intelligence, Wisdom, or Charisma, though most commonly Wisdom.
- ***Ability checks***: An ability check is an attempt to perform a specific task, and the associated ability and DC are set by the game for that task. If the final result of the roll equals or exceeds the DC, the attempt is successful.

A Difficulty Class (or DC) is a number rolled against when making ability checks and saving throws. It represents how difficult a task is to accomplish.

The number is determined by the task being attempted or – in the case of saving throws – the spell, condition, or action which must be overcome.

### Natural 1s and 20s

Rolling an unmodified 1 or 20 on a d20 roll is referred to as a "natural 1" or "natural 20". When making an attack roll or ability check, rolling a natural 1 is always an automatic failure,[2] while a natural 20 is always an automatic success, regardless of the final result after modifiers are applied.

Unlike attack rolls and ability checks, most saving throws are not guaranteed to fail or succeed when the d20 result is a natural 1 or natural 20, unless they are to maintain [concentration](concentration.md) or occur during dialogue.

### Advantage and disadvantage

Many situations and conditions give creatures [Advantage](advantage.md) or [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on d20 rolls. A creature that makes a roll with advantage rolls two d20s separately, and uses the higher of the two results. If they have disadvantage, they use the lower of the two.

Creatures receive no additional benefit or penalty from having multiple sources of advantage or disadvantage on a dice roll, and still only roll twice. In addition, if creatures have both advantage and disadvantage on a roll, these conditions cancel each other out, and only a single d20 is rolled, even if they have multiple sources of either.

For an exhaustive list of sources of advantage and disadvantage, see the following pages:

- For attack rolls: [Advantage](../lists/list-of-sources-of-advantage-and-disadvantage-on-attack-rolls.md) and [Disadvantage](../lists/list-of-sources-of-advantage-and-disadvantage-on-attack-rolls.md)
- For saving throws: [Advantage](../lists/list-of-features-and-items-that-affect-saving-throws.md) and [Disadvantage](../lists/list-of-features-and-items-that-affect-saving-throws.md)

When determining a [passive skill score](passive-checks.md), having advantage or disadvantage simply adds or subtracts a flat 5 from the result.

## Ability checks

Ability checks are dice rolls made to determine whether a creature succeeds or fails at a task. They are rolled against the task's DC. The DC of these checks are generally predetermined by the game. Each ability check is made using one of the six [abilities](abilities.md) in the game, and creatures add an ability's corresponding ability score modifier to the results of ability checks they make.

### Skills

Ability checks are usually made using a specified skill. Skills are specific areas of expertise, each associated with an ability that characters can be proficient in.

Characters add their proficiency bonus to any ability checks they make using skills they are proficient in.[3]

| [Strength](abilities/strength.md) [Athletics](skills/athletics.md) | [Dexterity](abilities/dexterity.md) [Acrobatics](skills/acrobatics.md) <br>[Sleight of Hand](skills/sleight-of-hand.md) <br>[Stealth](skills/stealth.md) | [Constitution](abilities/constitution.md) None | [Intelligence](abilities/intelligence.md) [Arcana](skills/arcana.md) <br>[History](skills/history.md) <br>[Investigation](skills/investigation.md) <br>[Nature](skills/nature.md) <br>[Religion](skills/religion.md) | [Wisdom](abilities/wisdom.md) [Animal Handling](skills/animal-handling.md) <br>[Insight](skills/insight.md) <br>[Medicine](skills/medicine.md) <br>[Perception](skills/perception.md) <br>[Survival](skills/survival.md) | [Charisma](abilities/charisma.md) [Deception](skills/deception.md) <br>[Intimidation](skills/intimidation.md) <br>[Performance](skills/performance.md) <br>[Persuasion](skills/persuasion.md) |
|---|---|---|---|---|---|

| Ability Score | Skills |
|---|---|
| **[Charisma](abilities/charisma.md)** | • [Deception](skills/deception.md)<br>• [Intimidation](skills/intimidation.md)<br>• [Performance](skills/performance.md)<br>• [Persuasion](skills/persuasion.md) |
| **[Constitution](abilities/constitution.md)** | • None |
| **[Dexterity](abilities/dexterity.md)** | • [Acrobatics](skills/acrobatics.md)<br>• [Sleight of Hand](skills/sleight-of-hand.md)<br>• [Stealth](skills/stealth.md) |
| **[Intelligence](abilities/intelligence.md)** | • [Arcana](skills/arcana.md)<br>• [History](skills/history.md)<br>• [Investigation](skills/investigation.md)<br>• [Nature](skills/nature.md)<br>• [Religion](skills/religion.md) |
| **[Strength](abilities/strength.md)** | • [Athletics](skills/athletics.md) |
| **[Wisdom](abilities/wisdom.md)** | • [Animal Handling](skills/animal-handling.md)<br>• [Insight](skills/insight.md)<br>• [Medicine](skills/medicine.md)<br>• [Perception](skills/perception.md)<br>• [Survival](skills/survival.md) |

Custom characters gain proficiency in two skills based on their chosen [background](https://bg3.wiki/wiki/Background) during character creation, with [origin](https://bg3.wiki/wiki/Origin) characters having predetermined backgrounds. All characters can choose 2 more skills to be proficient in from a list of skills determined by their [class](https://bg3.wiki/wiki/Class) ([bards](../classes/bard.md) and [rangers](../classes/ranger.md) choose 3, while [rogues](../classes/rogue.md) choose 4).

Additionally, some [races](../races/races.md), subclasses, and [feats](../feats/feats.md) also grant proficiency in specific skills, and [bards](https://bg3.wiki/wiki/Bards) receive the class feature [Jack of All Trades](../features/passive/jack-of-all-trades.md) at level 2, allowing them to add half their proficiency bonus (rounded down) to ability checks they make using skills they *are not* proficient in.

Proficiency does not stack – there is no benefit to having multiple sources of proficiency for a skill.

#### Expertise

Characters can also have expertise in a skill, which allows them to add *double* their proficiency bonus when making a corresponding ability check. While it is possible to have both proficiency and expertise in a skill, they do not stack. However, some sources of expertise do require the character to already be proficient in a skill.

Sources of expertise that require prior proficiency in the respective skill include:

- [Bards](../classes/bard.md) gain expertise in any two skills they are proficient in at both levels 3 and 10.
- [Rogues](../classes/rogue.md) gain expertise in any two skills they are proficient in at both levels 1 and 6.

Sources of expertise that do not require prior proficiency in the respective skill include:

- A [Rock gnome's](../races/gnome.md) expertise in [History](skills/history.md)
- A [Knowledge Domain](../classes/subclasses/knowledge-domain.md) [Cleric's](../classes/cleric.md) selection of expertise in two of the following skills at level 1: [Arcana](skills/arcana.md), [History](skills/history.md), [Nature](skills/nature.md), or [Religion](skills/religion.md)
- Expertise in [Deception](skills/deception.md) and [Performance](skills/performance.md) from the [Actor](../feats/feats.md) feat
- Expertise in [Deception](skills/deception.md), [Intimidation](skills/intimidation.md), and [Persuasion](skills/persuasion.md) from the [Illithid Expertise](../features/illithid-powers/illithid-expertise.md) feature

### Types of ability checks

- **Automatic rolls**: Some ability checks are automatic. For example, when a creature approaches a trap, a [Perception](skills/perception.md) check is rolled to determine whether they notice it. Perception is a Wisdom skill, so the creature adds their Wisdom modifier and, if proficient in Perception, their proficiency bonus to the ability check.
- **During dialogue**: Ability checks are also common during dialogue, where some responses require an ability check to determine the outcome. Examples include using Charisma skills like [Persuasion](skills/persuasion.md), [Deception](skills/deception.md), or [Intimidation](skills/intimidation.md) to influence others, or Intelligence skills like [Arcana](skills/arcana.md), [History](skills/history.md), or [Religion](skills/religion.md) to determine or remember facts. Before these checks, a button labelled "Add Bonus" appears along the bottom of the screen,[4] allowing the player character and other party members to use certain spells and / or items to grant bonuses to the check. This is also possible when making ability checks while interacting with objects, such as when disarming traps or picking locks.
- **Contests**
  - A contest is a situation in which two creatures both make a roll, and the one with the better roll wins. One could also say that one creature makes a roll to determine the [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) for the other creature's roll. An example is attacking while [hidden](../features/actions/hide.md), in which case the target rolls Perception and the attacker rolls Stealth to contest it.
  - This may also involve a [passive check](https://bg3.wiki/wiki/Passive_check) instead of an active roll. For example, a hiding player character in the line of sight of a non-allied creature must make a Stealth check contesting the other creature's passive Perception score. Another example is attempting to [Shove](../features/actions/shove.md) or [Throw](../features/actions/throw.md) a creature, in which case the creature making the attempt rolls an [Athletics](skills/athletics.md) check, which contests the other creature's passive Athletics or [Acrobatics](skills/acrobatics.md) score (whichever is higher).

#### Frequency of checks

Perception is among the most commonly rolled skills in the game, as it automatically triggers around traps, hidden objects, and ambushes.

Of the 3 skills that only appear in dialogue, Persuasion, Deception, and Intimidation, Persuasion is the most common (appearing in 293 dialogs), followed by Intimidation (appearing in 209 dialogs), and Deception (147 dialogs).[*verify*]

Of the two skills that are used in melee combat, Athletics and Acrobatics, Athletics is generally more useful, as Athletics is checked both when shoving, and being shoved – Acrobatics is only checked on being shoved. Athletics also has more checks outside of combat than Acrobatics (which only has 2 non-combats checks in the whole game).[*verify*]

Arcana is among the most common lore checks, and often enables options for using magical devices. Animal Handling, Medicine, and Performance rolls are less common, and Animal Handling does not appear as an option if [Speak with Animals](../spells/level-1/speak-with-animals.md) is available.

## Saving throws

Saving throws represent a creature's attempt to "save" themself from harm. Spells and actions taken by other creatures frequently allow their targets to attempt a save, as do hazards like [traps](https://bg3.wiki/wiki/Traps) and [surfaces](https://bg3.wiki/wiki/Surface). Each save has an associated ability and a save DC that creatures attempting to 'save' roll against. When attempting a save, a creature adds the ability score modifier of that save's associated ability; if they are proficient in saves made using that ability, they add their proficiency bonus as well.

While the result of an attempted saving throw is always binary – either a success or a failure – the exact outcome of a successful save depends on the effect in question. Typically, the damage or conditions inflicted by the associated effect will be reduced in severity, or sometimes negated entirely.

As stated above, saving throws do not automatically fail or succeed on natural 1s and natural 20s, except when made to maintain [concentration](concentration.md) or during dialogue.

A [number of features](../lists/list-of-features-and-items-that-affect-saving-throws.md) affect saving throws, and some [races](../races/races.md) have advantage on certain types of saves.

### Save proficiency

Each class grants proficiency in saving throws with two abilities. Though when multiclassing, only the first class taken grants saving throw proficiencies (unless they come from a separate feature, like [Iron Mind](../features/passive/iron-mind.md)). An additional save proficiency can be gained by taking the [Resilient](https://bg3.wiki/wiki/Resilient) feat.

| Class | [STR](https://bg3.wiki/wiki/STR) | [DEX](https://bg3.wiki/wiki/DEX) | [CON](https://bg3.wiki/wiki/CON) | [INT](https://bg3.wiki/wiki/Int) | [WIS](https://bg3.wiki/wiki/WIS) | [CHA](https://bg3.wiki/wiki/CHA) |
|---|---|---|---|---|---|---|
| [Barbarian](../classes/barbarian.md) | ✓ |  | ✓ |  |  |  |
| [Bard](../classes/bard.md) |  | ✓ |  |  |  | ✓ |
| [Cleric](../classes/cleric.md) |  |  |  |  | ✓ | ✓ |
| [Druid](../classes/druid.md) |  |  |  | ✓ | ✓ |  |
| [Fighter](../classes/fighter.md) | ✓ |  | ✓ |  |  |  |
| [Monk](../classes/monk.md) | ✓ | ✓ |  |  |  |  |
| [Paladin](../classes/paladin.md) |  |  |  |  | ✓ | ✓ |
| [Ranger](../classes/ranger.md) | ✓ | ✓ |  |  |  |  |
| [Rogue](../classes/rogue.md) |  | ✓ |  | ✓ |  |  |
| [Sorcerer](../classes/sorcerer.md) |  |  | ✓ |  |  | ✓ |
| [Warlock](../classes/warlock.md) |  |  |  |  | ✓ | ✓ |
| [Wizard](../classes/wizard.md) |  |  |  | ✓ | ✓ |  |

### Save DCs

The Difficulty Class rolled against when attempting to save is called the save DC. A successful save can mean completely avoiding negative effects, reducing the damage received (usually by half), or both. For example, successfully saving against a spike trap could mean that a creature takes no damage because it successfully evades the spikes. On the other hand, if caught in the area of effect of a [Fireball](../spells/level-3/fireball.md) spell, a successful save merely halves the damage. Saving against a [Thunderwave](../spells/level-1/thunderwave.md) spell both halves the damage taken and prevents a creature from being pushed by the spell.

Different mechanics calculate save DC differently:*[See: Bugs]*

- **Spell save DC**: The Difficulty Class of a spell that can be saved against is determined through the following formula: 8 + proficiency bonus + spellcasting ability modifier

- Each class, except for fighter and rogue, has a spellcasting ability which is used for its class features (features that appear under a class's tab in the spellbook) and spells that call for a spellcasting ability modifier. Some non-class features also use this spellcasting ability, such as spells cast through items (including [scrolls](../items/consumables/scrolls.md)), free recasts of recastable spells (regardless of source), and [illithid powers](../features/illithid-powers/illithid-powers.md). A multiclassed character uses the spellcasting ability of their newest class (the class in which they most recently reached level 1) for non-class features. There are some class features which are bugged and will incorrectly use the newest class's spellcasting ability, as noted on those features' pages.

- Fighter and rogue do not have a spellcasting ability properly defined, and so use the caster's default spellcasting ability. The default spellcasting ability is Intelligence for custom characters, as well as the Origin characters [Astarion](../creatures/astarion.md), [The Dark Urge](../characters/the-dark-urge-origin.md), [Gale](https://bg3.wiki/wiki/Gale), [Karlach](../creatures/karlach.md), and [Lae'zel](https://bg3.wiki/wiki/Lae'zel); Wisdom is used by [Halsin](https://bg3.wiki/wiki/Halsin), [Jaheira](https://bg3.wiki/wiki/Jaheira), [Minsc](https://bg3.wiki/wiki/Minsc), [Minthara](https://bg3.wiki/wiki/Minthara), and [Shadowheart](https://bg3.wiki/wiki/Shadowheart); and finally, [Wyll](https://bg3.wiki/wiki/Wyll) uses Charisma. For a monoclassed character, this works as expected, but if they are multiclassed and their most recently taken class was fighter or rogue, then the next most recent class's spellcasting ability will be used instead.

- The Arcane Trickster and Eldritch Knight subclasses, however, *do* properly define Intelligence as their spellcasting ability, and so both of those subclasses will behave as expected on a multiclassed character. Even though the spellcasting ability for those subclasses is only defined after level 3, the newest class is still the most recent to reach level 1.

- Spellcasting Ability [Intelligence](abilities/intelligence.md) [Wisdom](abilities/wisdom.md) [Charisma](abilities/charisma.md) [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster)<br> [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)<br> [Wizard](../classes/wizard.md) [Cleric](../classes/cleric.md)<br> [Druid](../classes/druid.md)<br> [Monk](../classes/monk.md)<br> [Ranger](../classes/ranger.md) [Barbarian](../classes/barbarian.md)<br> [Bard](../classes/bard.md)<br> [Paladin](../classes/paladin.md)<br> [Sorcerer](../classes/sorcerer.md)<br> [Warlock](../classes/warlock.md)

- Certain [conditions and equipment](https://bg3.wiki/wiki/List_of_sources_that_affect_Spell_Save_DC) worn by the caster can also affect their spell save DC.
- Spellcasting classes can check their spell save DC in the spellbook (shortcut "K"). A target's saving throws can be checked by examining them (shortcut "T").

- **Weapon action DC**
  - Most weapons allow proficient users to perform special "[weapon actions](../features/actions/weapon-actions.md)", which are typically limited to once per short rest (e.g., [Backbreaker](https://bg3.wiki/wiki/Backbreaker)). These actions often include the chance to inflict a condition on the target, and these conditions require the target to attempt a save to avoid them. Each weapon action can grant its own inherent bonus to DC that is not listed anywhere, but is frequently +2. The Difficulty Class of saves against weapon actions is calculated as follows: Weapon Action DC = 8 + proficiency bonus + [Strength](abilities/strength.md) or [Dexterity](abilities/dexterity.md) modifier (whichever is higher) + inherent weapon action bonus DC
  - Equipment other than weapons may have features that use weapon action DC. Some class features also use weapon action DC, notably most manoeuvres of a [Battle Master](../classes/subclasses/battle-master.md), and many [monk](../classes/monk.md) abilities, such as [Stunning Strike](https://bg3.wiki/wiki/Stunning_Strike_(Unarmed)).
  - Some [unique weapons actions](../features/actions/weapon-actions.md) instead use spell save DC.

- **Hybrid save DC**: Certain weapon actions, notably [Concussive Smash](https://bg3.wiki/wiki/Concussive_Smash), instead allow the acting creature to either use their spell save DC or weapon action DC with a +2 bonus, whichever is higher.

- **Fixed Save DC**: In the case of threats which do not originate from a spellcaster, such as a trap or poisonous apple, the game sets the DC based on how serious the threat is intended to be. For example, a slightly spoiled tart could impose a DC 5 Constitution save when eaten, whereas a potent snake venom could impose a DC 15 Constitution save on the victim. Many consumable items, such as elemental [arrows](../items/consumables/arrows.md), [throwables](../items/consumables/grenades.md), and [coatings](../items/consumables/coatings.md), use fixed save DCs.

### Death saving throws

Death saving throws are a special type of saving throw made by playable characters after they have been [Downed](../conditions/downed.md). Death saves are made once per turn while the character remains Downed. Death saves are always DC 10. If a Downed character receives damage from any source that is not a critical hit, they automatically fail one death saving throw. A critical hit against a Downed character results in 2 failed saves. Melee attacks against a Downed target are always classified as critical hits.

Playable characters [die](https://bg3.wiki/wiki/Dead) when three failures are accumulated or stabilise when three successes are accumulated, whichever happens first.

Death saving throws are not associated with an ability score and so do not get any ability score modifiers, nor do they benefit from a proficiency bonus. They only benefit from bonuses which apply to all saving throws (such as [Bless](https://bg3.wiki/wiki/Bless)) or specifically to death saves (such as from the [Family Ring](https://bg3.wiki/wiki/Family_Ring)).

## Attack rolls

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

When a creature rolls a natural 1 on an attack roll, the attack is a critical miss.[2][5] Critical misses automatically fail regardless of the target's AC or attack roll modifiers.

### Armour Class

Armour Class (AC) is a measurement of how difficult a creature is to hit with an attack. In order to successfully hit a creature, the results of an attack roll must be equal to or greater than the target's Armour Class. AC can be increased by equipping [armour](../equipment/armour/armour.md) and [shields](https://bg3.wiki/wiki/Shields), by selecting certain [feats](../feats/feats.md) when levelling up, or by utilising certain [spells](../spells/spells.md).

#### Base formula

The formula which determines AC when not wearing armour is:

- 10 + Dexterity modifier + shield bonus + other bonuses and penalties

If armour is equipped, then its AC value will be used instead of 10. The AC bonus from Dexterity is typically capped at +2 when wearing medium armour,[6][7] and is removed entirely when wearing heavy armour.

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

## Damage rolls

The base damage dealt by a [weapon](https://bg3.wiki/wiki/Weapon), [spell](https://bg3.wiki/wiki/Spell), class [action](resources.md), or [condition](https://bg3.wiki/wiki/Condition) is usually determined by a damage roll. Damage rolls always have an associated [damage type](https://bg3.wiki/wiki/Damage_type) that is given in dice notation, e.g., 1d4 [Piercing](https://bg3.wiki/wiki/Piercing) or 2d6 [Fire](../unsorted/fire.md).

### Damage modifiers

Modifiers added to damage rolls are only added *once* per source, even if multiple dice are rolled.

Whether an ability score modifier is added to a damage roll depends on the attack:

- When making weapon attacks, the attacking creature usually adds the same ability score modifier to both the attack roll and damage roll.
- Ability score modifiers are not normally added to damage rolls for spells and spell attacks, unless specifically enabled by a feature such as [Agonising Blast](https://bg3.wiki/wiki/Agonising_Blast). Though not stated in the spell's description, [Shadow Blade](https://bg3.wiki/wiki/Shadow_Blade) adds the higher of the caster's Strength or Dexterity modifiers to its damage when making weapon attacks, in contrast to [Flame Blade](https://bg3.wiki/wiki/Flame_Blade).

Proficiency bonuses are not added to damage rolls unless the attack being used states otherwise, such as [Shadowsoaked Blow](https://bg3.wiki/wiki/Shadowsoaked_Blow), or if enabled by a feature, such as [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade's_Curse).

## Other rolls

- **Healing**: [Healing](healing.md) restores a target's [hit points](hit-points.md) similarly to damage rolls. Healing rolls may also add modifiers, but there is no general rule for this; any bonuses are determined by the source of the healing. For example, a [Potion of Healing](https://bg3.wiki/wiki/Potion_of_Healing) restores 2d4+2 [Hit Points](hit-points.md). There are magic items, class features, and other effects which provide bonuses to healing, for example, the [Life Domain](../classes/subclasses/life-domain.md) cleric's [Disciple of Life](../features/passive/disciple-of-life.md) feature.
- **Wild Magic**: When a [Wild Magic](https://bg3.wiki/wiki/Wild_Magic_(sorcerer_subclass)) sorcerer casts a levelled spell, a d20 is rolled to determine if they will trigger a [Wild Magic](https://bg3.wiki/wiki/Wild_Magic_(passive_feature)) surge. A surge is triggered only when the outcome is 20. The resulting effect is also determined with a dice roll, as are the similar [Wild Magic](https://bg3.wiki/wiki/Wild_Magic_(barbarian_subclass)) barbarian surge effects for [Rage: Wild Magic](https://bg3.wiki/wiki/Rage:_Wild_Magic).

## Karmic Dice

When the Karmic Dice option[8] is enabled (as it is by default), the game alters the probability distribution of damage rolls and forces occasional automatic successes whose probability increases with each failed roll. While it does not directly penalise lucky streaks,[9][10] the benefits of Karmic Dice also apply to NPCs, including enemies. Larian described using Karmic Dice as akin to having a "friendly DM".[url 3]

The automatic success mechanic applies to attack rolls, the saving throws of targets, and ability checks made in dialogue. It does not apply to ability checks made outside of dialogue, such as picking locks or Perception checks to discover hidden objects. When making a saving throw, Karmic Dice only help the creature causing the save by making a target fail their save; they never cause a saving throw to succeed. Because of this, enabling Karmic Dice increases the probability of failed saves.[11]

### Karmic Debt

Internally, the game keeps track of the probability, p, to succeed any given roll. If the roll is failed, this amount is added to a "debt". This debt is tracked separately for each player (in a singleplayer game, this would include the entire party), allied NPCs, and enemies. Summons and [attached followers](../characters/companions.md) count towards the debt of the player controlling them. Dialogue checks are tracked separately, and each player has their own dialogue debt. If a creature with positive debt makes a roll, the game performs a hidden roll to see if it automatically passes. The probability of an automatic success is p1−Debt. On an automatic success, the game then randomly chooses a d20 value among those that would have succeeded. By consequence, an automatic success on attacks that are less likely to succeed are more likely to be critical hits, and on attacks that can only succeed with a 20, they always are. The game then subtracts 2(1−p) from the relevant faction's karmic debt. If an automatic success does not occur, the roll is resolved as usual.

Note that for this purpose, succeeding a saving throw against an enemy spell counts as a failed roll for the enemy (and vice versa), so here p is the probability to fail a given save, and debt is added on each success.

#### Bugs with Karmic Dice

- There are some[*verify*] bugged dialogues which treat the speaking character as both source and target of a check or save. This functionally wields the character's own karmic debt against them, making the game believe that their goal is to fail the check, which causes debt to accumulate on successes, and the triggering of an automatic success actually forces the check to fail. One example of this is the dialogue with the [Mirror of Loss](https://bg3.wiki/wiki/Mirror_of_Loss).
  - When calculating the probability of a check's success, p, the game does not take the effect of [Reliable Talent](https://bg3.wiki/wiki/Reliable_Talent) into account, causing significant debt to accumulate even if a roll is guaranteed to succeed.
  - Forced failures override effects such as Reliable Talent, which would otherwise guarantee a successful check.

### Damage Distribution

A secondary effect of enabling Karmic Dice is that damage rolls are made against a [normal distribution](https://en.wikipedia.org/wiki/normal_distribution), with a mean equal to D+12 and a standard deviation equal to (D−1)(13−D120) for a D-sided damage die, rather than a [discrete uniform distribution](https://en.wikipedia.org/wiki/discrete_uniform_distribution). The effect of this is to reduce the variance of the rolls and skew them to the mean. Thus, features which reduce damage variance, such as [Great Weapon Fighting](../features/passive/great-weapon-fighting.md) and [Savage Attacker](https://bg3.wiki/wiki/Savage_Attacker), are less effective when Karmic Dice are enabled.

## Mathematics

A wide variety of mathematics can be applied to understand dice roll mechanics in greater depth.

### Armour Class mathematics

Armour Class becomes increasingly useful (in an increasingly non-linear fashion) the greater it is. For example, the increase in effectiveness from 19 to 20 AC is *greater* than the increase in effectiveness from 16 to 17. To illustrate this:

- If a defender has 16 AC and 10 HP, and the attacker has +5 to attack rolls, and deals 2 damage per attack, the defender will survive for 10 turns on average, because the attack has a 50% chance to hit. If the defender's AC was increased to 17 (chance to hit drops to 45%), they will instead survive for an average of ~11.11 rounds - an improvement of ~11.1%.
- If the defender starts with 19 AC (35% chance to be hit), they will survive for an average of ~14.29 rounds. But if their AC is increased to 20 (30% chance to be hit), they will be able to survive for an average of ~16.67 rounds (a ~16.67% increase in effectiveness).
- The difference from 24 to 25 is even greater, granting a *100%* increase in effectiveness (50 vs 100 rounds).

### Damage roll mathematics

Due to the mathematics of dice rolls, the difference between, say, 1d8 and 2d4 is more than just the higher minimum value of 2 on the roll of 2d4. With the d8, each outcome has the same probability. One has an equal chance of getting a 5 and an 8. On the other hand, the 2d4 roll is statistically more likely to lead to a total value of 5, rather than a total value of 8. This is better explained with a table of all possible outcomes:

| + | + | **1** | **2** | **3** | **4** |
|---|---|---|---|---|---|
| **1st roll** | **1** | 2 | 3 | 4 | **5** |
| **1st roll** | **2** | 3 | 4 | **5** | 6 |
| **1st roll** | **3** | 4 | **5** | 6 | 7 |
| **1st roll** | **4** | **5** | 6 | 7 | 8 |

Notice how often the 5 appears in the possibilities for the total value (4 out of 16 possibilities) versus how often the 8 appears (1 out of 16). This means a roll of 2d4 has a 25% chance of resulting in 5 points of damage, but only a 6.25% chance of resulting in 8 points of damage. Meanwhile, the 1d8 roll actually has a higher chance of resulting in the maximum damage value of 8, since 1 out of 8 possibilities (12.5%) result in an 8. However, the average roll of 2d4 is 5 damage, while the average roll of 1d8 is only 4.5. Therefore, 2d4 is generally more consistent in damage output and results in higher rolls in the long run.

### Advantage mathematics

#### Effects of advantage on success

The benefits of rolling with advantage (or the detriments of rolling with disadvantage) change depending on the target number one needs on the 1d20 roll to succeed. The bonus from advantage can be as large as 24-25% when needing a 9, 10, 11, 12, or 13 on the 1d20 roll, and as small as 9% if one needs to roll a 19.

| Target on 1d20 | Normal Roll | Roll With Advantage | Roll With Disadvantage |
|---|---|---|---|
| 1 | 100% | 100% | 100% |
| 2 | 95% | 99.75% | 90.25% |
| 3 | 90% | 99% | 81% |
| 4 | 85% | 97.75% | 72.25% |
| 5 | 80% | 96% | 64% |
| 6 | 75% | 93.75% | 56.25% |
| 7 | 70% | 91% | 49% |
| 8 | 65% | 87.75% | 42.25% |
| 9 | 60% | 84% | 36% |
| 10 | 55% | 79.75% | 30.25% |
| 11 | 50% | 75% | 25% |
| 12 | 45% | 69.75% | 20.25% |
| 13 | 40% | 64% | 16% |
| 14 | 35% | 57.75% | 12.25% |
| 15 | 30% | 51% | 9% |
| 16 | 25% | 43.75% | 6.25% |
| 17 | 20% | 36% | 4% |
| 18 | 15% | 27.75% | 2.25% |
| 19 | 10% | 19% | 1% |
| 20 | 5% | 9.75% | 0.25% |

#### Effects of advantage on the average of dice rolls

A more general way of looking at advantage/disadvantage is calculating the effect on the average of dice rolls. This makes it more broadly applicable than looking at specific rolls and makes it easier to compare to other bonuses and penalties which may apply to a roll.

For this we first need to clarify the notations used below: Dn represents an n-sided die, P(i) is the probability that a variable has value a, 𝔼 denotes the average or expected value of a roll, and ∑i=abxi denotes the sum of a series of numbers x over an index i with i going from a through b.

The formula to calculate the expected value, 𝔼[x], of a variable x is equal to the sum of every possible value of x multiplied by the chance for x to have that value.

In the case of an n-sided die, Dn, this becomes:

𝔼[Dn]=∑i=1n(i⋅P(i))

For a regular dice roll the probability distribution is uniform, which means P(i)=1/n for any i, and using ∑i=1ni=12n(n+1), we get

𝔼[Dn]=∑i=1n(i⋅P(i))=1n(n(n+1)2)=n+12

For a dice roll with advantage the chance to roll the number i is equal to the chance that the first die rolls i multiplied by the chance that the second die rolls i or less, multiplied by 2 (because the 2 dice are interchangeable), minus the chance of both dice rolling i (because we counted that possibility twice by multiplying by 2). This gives

Padv(i)=2P(i)∑j=1iP(j)−P(i)2=21n⋅in−1n2=2i−1n2

Applying that to the formula of an average of a die Dn we get

𝔼[Dn with advantage]=∑i=1ni⋅2i−1n2=2n2⋅∑i=1ni2−1n2⋅∑i=1ni

Here we can use that the sum of squares is ∑i=1ni2=16n(n+1)(2n+1), which gives

𝔼[Dn with advantage]=2n2(n(n+1)(2n+1)6)−1n2(n(n+1)2)=2n3+1+13n−12−12n=2n3+12−16n

To know what bonus having advantage gives to our roll, we calculate

𝔼[Dn with advantage]−𝔼[Dn]=2n3+12−16n−n+12=16(n−1n)

When we apply this expression to a d20, the result is that having advantage is equivalent to an average bonus of +3.325.

Because of symmetry, having disadvantage instead of advantage means we can simply make the permutation of {1,…,n}→{n,…,1} for the values of dice rolls and all the calculations will remain the same. Therefore, *the size of the bonus of advantage* is equal to *the size of the penalty of disadvantage.*

#### Effects of advantage on critical rolls

When making an ability check, attack roll, or saving throw, a 1 or a 20 is (almost) always treated as a critical failure[2] or success, respectively, regardless of the results after any potential modifiers are added. On die rolls without advantage or disadvantage, this effectively means there is a 1/20 (or 5%) chance of either a critical success or failure.

Having advantage or disadvantage has significant impact on increasing or decreasing the chance of critical successes and Failures. For example, when rolling with advantage, the only way to get a Critical Failure is to roll *two* 1s at the same time. The odds of this result are 1/20⋅1/20=1/400 (or 0.25%). Conversely, rolling a Critical Success is far more likely - out of the 400 possible dice roll outcomes, 39 will result in a 20 (rolling 20 on the first die and 1, 2, 3,... 20 on the second die, plus rolling 20 on the second die and 1, 2, 3,... 20 on the first die, minus one so that the result of two 20s is not doubly-counted). The odds of this result are 39/400 (or 9.75%). The opposite is true for rolling with disadvantage: a Critical Success has a 0.25% chance and a Critical Failure has a 9.75% chance.

Effectively, rolling with advantage means that critical failures are *20 times *less* likely*, and critical successes are almost *twice* as likely, while the inverse is true for disadvantage.

| Outcome | Normal Roll | Roll With Advantage | Roll With Disadvantage |
|---|---|---|---|
| Critical Failure (1) | 5% | 0.25% | 9.75% |
| Critical Success (20) | 5% | 9.75% | 0.25% |

## External Resources

- [The unexpected logic behind rolling multiple dice and picking the highest](https://www.youtube.com/watch?v=X_DdGRjtwAo) – Matt Parker
- [Advantage and Disadvantage in D&D Next: The Math](http://onlinedungeonmaster.com/2012/05/24/advantage-and-disadvantage-in-dd-next-the-math/) (Blog with Text and Tables) by The Online Dungeon Master (Michael Iachini)
- [D&D 5e: Probabilities for Advantage and Disadvantage](https://statmodeling.stat.columbia.edu/2014/07/12/dnd-5e-advantage-disadvantage-probability/) (Blog with Graphs and Tables) by Bob Carpenter
- [How good is Advantage in D&D?](https://www.youtube.com/watch?v=R0gewfLILw0) – Joseph Newton
- [Everything you ever wanted to know about Karmic Dice](https://redd.it/1ovj329) reddit post by [Jukervic](https://www.reddit.com/user/Jukervic/)

## Bugs

- Tooltips for a saving throw on a specific spell or other type of ability incorrectly calculate the DC using the caster's ability score modifier for the ability targeted by the save.
  - For example, if a [Cleric](../classes/cleric.md) has the cantrip [Sacred Flame](https://bg3.wiki/wiki/Sacred_Flame), then the tooltip for Sacred Flame's Dexterity save will incorrectly calculate its spell save DC as 8 + the cleric's *Dexterity* modifier + proficiency bonus. Sacred Flame's true spell save DC would be 8 + the cleric's *Wisdom* modifier + proficiency bonus.

## Notes

1. ↑ Some weapons have the [Melee Caster](https://bg3.wiki/wiki/Melee_Caster) passive, which allows them to use their spellcasting ability modifier instead. The spell [Shillelagh](../spells/level-0/shillelagh.md) has a similar effect. The [warlock](../classes/warlock.md)'s [Pact of the Blade](https://bg3.wiki/wiki/Pact_of_the_Blade_(passive_feature)) feature enables them to use Charisma for their weapon attacks.
2. ↑ 2.0 2.1 2.2 [Halfling Luck](https://bg3.wiki/wiki/Halfling_Luck) allows the first instance of almost all natural 1 rolls to be re-rolled. While another 1 can be rolled again, this is rare, thus allowing this racial feat to negate most critical failures.
3. ↑ These rolls are often referred to as "skill checks" by the community, although they are not referred to as such in-game.
4. ↑ Certain story events do not allow adding bonuses in this way, such as some checks to resist the [Dark Urge](../characters/the-dark-urge-origin.md).
5. ↑ When on the [Nautiloid](https://bg3.wiki/wiki/Nautiloid), party members and their summons cannot critically miss.
6. ↑ The [Medium Armour Master](https://bg3.wiki/wiki/Medium_Armour_Master_(feat)) feat increases the cap from +2 to +3.
7. ↑ Four rare medium armours have the [Exotic Material](https://bg3.wiki/wiki/Exotic_Material) passive, which allows the wearer to add their full Dexterity modifier to AC: [Armour of Agility](https://bg3.wiki/wiki/Armour_of_Agility), [Sharpened Snare Cuirass](https://bg3.wiki/wiki/Sharpened_Snare_Cuirass), [Unwanted Masterwork Scalemail](https://bg3.wiki/wiki/Unwanted_Masterwork_Scalemail), and [Yuan-Ti Scale Mail](https://bg3.wiki/wiki/Yuan-Ti_Scale_Mail).
8. ↑ Previously referred to as "Loaded Dice"
9. ↑ In Early Access Hotfix 10,[url 1] Larian wrote: "We introduced loaded dice in Patch 4 to try to smooth out the extremes of the dice-rolling bell curve... From now on, loaded dice will only bend RNG in the rolling character's favour. That means you will not be made to miss to make up for a lucky streak of hits. This change also applies to NPC's and enemies."
10. ↑ A much-discussed case where enemies hit far more often was tied to a bug that Larian says was fixed before full release.[url 2]
11. ↑ The negative impacts of Karmic Dice, its potential abuse cases, and its impacts on long-term probability can be explored further in [this](https://redd.it/1ovj329) Reddit thread.

1. ↑ Larian Studios forum: Jess (2021-04-15). [Hotfix #10 Now Live! PC/Mac v4.1.104.3536 Stadia v4.1.103.0641](https://forums.larian.com/ubbthreads.php?Number=769744&ubb=showflat). Retrieved 2025-11-26. [Archived](https://web.archive.org/web/20250914070510/https://forums.larian.com/ubbthreads.php?ubb=showflat&Number=769744) from the original on 2025-09-14.
2. ↑ PCGamesN: Will Nelson (2023-07-29). [Baldur's Gate 3's rigged dice rolls won't give NPCs 400% extra damage](https://www.pcgamesn.com/baldurs-gate-3/karmic-dice-fix). Retrieved 2025-11-26. [Archived](https://web.archive.org/web/20250913022015/https://www.pcgamesn.com/baldurs-gate-3/karmic-dice-fix) from the original on 2025-09-13.
3. ↑ PC Gamer: Mollie Taylor (2023-08-11). [If you're stuck in the middle of Baldur's Gate 3's karmic dice debate, Larian says you should think of it like 'a friendly DM'](https://www.pcgamer.com/if-youre-stuck-in-the-middle-of-baldurs-gate-3s-karmic-dice-debate-larian-says-you-should-think-of-it-like-a-friendly-dm/). Retrieved 2025-11-26. [Archived](https://web.archive.org/web/20250406095938/https://www.pcgamer.com/if-youre-stuck-in-the-middle-of-baldurs-gate-3s-karmic-dice-debate-larian-says-you-should-think-of-it-like-a-friendly-dm/) from the original on 2025-04-06.
