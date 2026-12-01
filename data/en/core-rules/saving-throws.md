---
id: saving-throws
title_en: Saving throws
section: core-rules
source_url: https://bg3.wiki/wiki/Saving_throws
source_revision: 441477
source_lastmod: '2026-11-29T23:33:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
- Saving throws
---

# Saving throws

**Saving throws** are automatic dice rolls representing a creature’s attempt to “**save**” themselves from harm. They are provoked by [spells](../spells/spells.md), the hostile actions (other than [attacks](attacks.md)) of other creatures, or hazards like [traps](https://bg3.wiki/wiki/Traps) and [surfaces](https://bg3.wiki/wiki/Surface). Saves are always associated with a specific [ability](abilities.md) (except for death saving throws), and are always rolled against a target [Difficulty Class](https://bg3.wiki/wiki/Difficulty_Class) (DC), both determined by the triggering effect. When successful, they reduce or prevent harmful effects.

## Overview

All harmful effects that provoke a saving throw have an associated target number – a Difficulty Class (DC) – and an ability associated with its allowed save – referred to using terms like *Strength saving throw* or *Dexterity save*.

When attempting a saving throw, a creature rolls a d20 and adds the save's associated ability score modifier to the result. If they are [proficient](proficiency.md) in saves using that ability, they add their proficiency bonus as well. If the creature is under an effect of a buff or a debuff,[1] that effect's modifier is added to the formula.

Formula = d20 + [Ability score modifier](abilities.md) + [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) (if proficient) + [Other modifiers](../lists/list-of-features-and-items-that-affect-saving-throws.md) (if any)

The result is then compared against the effect's DC, and is considered a success if it equals or exceeds that number.

## Game mechanics

> This section is an excerpt from [Dice rolls § Saving throws](dice-rolls.md).[edit]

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

## Saving throws by type

- Charisma saving throws
- [Concentration saving throws](concentration.md)
- Constitution saving throws
- [Death saving throws](https://bg3.wiki/wiki/Death_Saving_Throw)
- Dexterity saving throws
- Intelligence saving throws
- Strength saving throws
- Wisdom saving throws

## See also

- [List of features and items that affect saving throws](../lists/list-of-features-and-items-that-affect-saving-throws.md)
- [List of sources that affect Spell Save DC](https://bg3.wiki/wiki/List_of_sources_that_affect_Spell_Save_DC)

## Bugs

- Tooltips for a saving throw on a specific spell or other type of ability incorrectly calculate the DC using the caster's ability score modifier for the ability targeted by the save.
  - For example, if a [Cleric](../classes/cleric.md) has the cantrip [Sacred Flame](https://bg3.wiki/wiki/Sacred_Flame), then the tooltip for Sacred Flame's Dexterity save will incorrectly calculate its spell save DC as 8 + the cleric's *Dexterity* modifier + proficiency bonus. Sacred Flame's true spell save DC would be 8 + the cleric's *Wisdom* modifier + proficiency bonus.

## Notes and references

1. ↑ [List of features and items that affect saving throws](../lists/list-of-features-and-items-that-affect-saving-throws.md)
