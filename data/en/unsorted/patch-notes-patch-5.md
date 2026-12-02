---
id: patch-notes-patch-5
title_en: Patch 5 Undocumented Changes
section: unsorted
source_url: https://bg3.wiki/wiki/Patch_notes/Patch_5
source_revision: 437872
source_lastmod: '2026-11-29T20:06:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories: []
---

# Patch 5 Undocumented Changes

Patch 5 released with an enormous changelog featuring major changes like the introduction of [Honour mode](https://bg3.wiki/wiki/Difficulty#Honour) and new epilogues. It also included hundreds of gameplay changes and fixes and ended with:

> *And many, many more fixes, improvements, tweaks, and labours of love!*

The aim of this article is to document these unlisted fixes, improvements, and tweaks.

## Honour mode

### Action economy

Honour mode features a number of changes to tighten the action economy.

- Extra actions granted through [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) or [Elixir of Bloodlust](https://bg3.wiki/wiki/Elixir_of_Bloodlust) no longer benefit from [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).
  - As an example, if you are [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) and have [Extra Attack](https://bg3.wiki/wiki/Extra_Attack), you can attack twice with your first action, but only once with the second action.
  - The extra action from [Action Surge](https://bg3.wiki/wiki/Action_Surge) still benefits from [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).
- [Pact of the Blade](https://bg3.wiki/wiki/Deepened_Pact) no longer stacks with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack). Previously, a multiclassed [Warlock](https://bg3.wiki/wiki/Warlock) with any martial class could get 3 attacks per action, and earlier than [Fighter](https://bg3.wiki/wiki/Fighter)'s [Improved Extra Attack](https://bg3.wiki/wiki/Improved_Extra_Attack).

These changes more closely match [the rules used in the tabletop game](https://bg3.wiki/wiki/D%26D_5e_rule_changes#Action_Economy).

Furthermore, [Mind Sanctuary](https://bg3.wiki/wiki/Mind_Sanctuary) in Honour Mode merely [hastens](https://bg3.wiki/wiki/Hastened_(condition)) characters within it, rather than allowing them to use actions and bonus actions interchangeably.

### Simplification of damage mechanics

> See [damage mechanics](https://bg3.wiki/wiki/Damage_mechanics) for details.

The interaction between different damage boosts can lead to unexpected (and exploitable) behavior. In particular, damage riders could get applied numerous times in a single attack with damage rider sources (DRS) causing the attack to deal much more damage than expected.

Honour mode makes sweeping changes to many items and effects to stop damage boosts from interacting with each other. Now, all (or most) damage bonuses are well-behaved and do not interact with each other. This essentially eliminated DRS as a concept in Honour mode. Many builds centered around exploiting DRS mechanics to deal hundreds (even thousands) of damage per round will not work in Honour mode.

In particular, the changes are:

- [Phalar Aluve: Shriek](https://bg3.wiki/wiki/Phalar_Aluve:_Shriek) no longer creates a separate damage instance (DRS) for every damage source. Instead, it adds bonus damage to each damage source.
- [Tavern Brawler](https://bg3.wiki/wiki/Tavern_Brawler) no longer creates a separate damage instance on throws.
- The weapons [Assassin's Touch](https://bg3.wiki/wiki/Assassin%27s_Touch), [Deep Delver](https://bg3.wiki/wiki/Deep_Delver), [Dragon's Grasp](https://bg3.wiki/wiki/Dragon%27s_Grasp), [Exterminator's Axe](https://bg3.wiki/wiki/Exterminator%27s_Axe), [Firestoker](https://bg3.wiki/wiki/Firestoker), [Shortsword of First Blood](https://bg3.wiki/wiki/Shortsword_of_First_Blood), [Blooded Greataxe](https://bg3.wiki/wiki/Blooded_Greataxe), [Render of Mind and Body](https://bg3.wiki/wiki/Render_of_Mind_and_Body), [Sword of Life Stealing](https://bg3.wiki/wiki/Sword_of_Life_Stealing), [Crimson Mischief](https://bg3.wiki/wiki/Crimson_Mischief), [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative), and [Rat Bat](https://bg3.wiki/wiki/Rat_Bat) all have had their DRS bonus damage removed and replaced with ordinary damage boosts.
- The abilities [Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack), [Colossus Slayer](https://bg3.wiki/wiki/Colossus_Slayer), [Divine Smite](https://bg3.wiki/wiki/Divine_Smite), [Divine Strike](https://bg3.wiki/wiki/Divine_Strike) have added checks to ensure that they do not receive extra bonus damage that should only be applied to the base attack.[*verify*]
- The on-jump AOE damage effect of the [Hamarhraft](https://bg3.wiki/wiki/Hamarhraft) does not get *any* other damage riders added. It is a flat 1d4.[*verify*]

### Item rarity and price changes

Several items have had their rarities changed for Honour mode. These are:

- [Martial Exertion Gloves](https://bg3.wiki/wiki/Martial_Exertion_Gloves): Rarity: Rare / Very rareHHonour
- [Caustic Band](https://bg3.wiki/wiki/Caustic_Band): Rarity: Uncommon / Very rareHHonour
- [Returning Pike](https://bg3.wiki/wiki/Returning_Pike): Rarity: Uncommon / RareHHonour
- [Ring of Flinging](https://bg3.wiki/wiki/Ring_of_Flinging): Rarity: Uncommon / RareHHonour
  - Previously it was always Rare, but now it is Uncommon outside of Honour mode.
- [Pearl of Power Amulet](https://bg3.wiki/wiki/Pearl_of_Power_Amulet): Rarity: Uncommon / RareHHonour
- [The Shadespell Circlet](https://bg3.wiki/wiki/The_Shadespell_Circlet): Rarity: Uncommon / RareHHonour

Additionally, around 100 items have had their prices adjusted, sometimes significantly. Some examples include:

- [Evasive Shoes](https://bg3.wiki/wiki/Evasive_Shoes): Price: 95 gp / 1050 gpHHonour
- [Fistbreaker Helm](https://bg3.wiki/wiki/Fistbreaker_Helm): Price: 60 gp / 420 gpHHonour
- [The Whispering Promise](https://bg3.wiki/wiki/The_Whispering_Promise): Price: 40 gp / 85 gpHHonour

### Miscellaneous balance changes

- [Perilous Stakes](https://bg3.wiki/wiki/Perilous_Stakes) can only target allies. No more applying easy damage [vulnerability](https://bg3.wiki/wiki/Vulnerability) to enemies.

## Universal changes

The following are changes that apply to all difficulties and modes.

### Spell changes

- The range of [Heal](https://bg3.wiki/wiki/Heal) increased from Range: 1.5 m (5 ft) to Range: 18 m (60 ft).
- [Otiluke's Resilient Sphere](https://bg3.wiki/wiki/Otiluke%27s_Resilient_Sphere) can now only be cast on targets of size large or smaller.
- [Wall of Ice](https://bg3.wiki/wiki/Wall_of_Ice) now correctly deals its 10d6 [Cold](https://bg3.wiki/wiki/Cold) damage explosion when broken. Previously, the only damage dealt was by the lingering cold air.
- Lockpicking and disarming traps now breaks [Invisible](https://bg3.wiki/wiki/Invisible) and has a chance to break [Greater Invisibility](https://bg3.wiki/wiki/Greater_Invisibility_(condition)).[*verify*]
- [Find Familiar](https://bg3.wiki/wiki/Find_Familiar) can now be cast only once per short rest

### Ability changes

- [Primal Stampede](https://bg3.wiki/wiki/Primal_Stampede) now allows a Constitution saving throw to avoid [Prone](https://bg3.wiki/wiki/Prone). The DC is 10 + Strength modifier.
- [Aspect of the Beast (Chimpanzee)](https://bg3.wiki/wiki/Aspect_of_the_Beast_(Chimpanzee)) now has a Constitution saving throw to avoid being [Blinded](https://bg3.wiki/wiki/Blinded). The DC is 8 + [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) + Dexterity modifier.

### Item changes

- Stacks of [Rhapsody](https://bg3.wiki/wiki/Rhapsody)'s Scarlet Remittance are now only gained by killing enemies. Previously, you could easily max the stacks by destroying inanimate objects like crates.
- [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy) now only gives [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy) when you inflict an effect on an enemy ([Threatened](https://bg3.wiki/wiki/Threatened) doesn't count). Previously, it would activate whenever you inflicted any effect on anything.
- [Shining Staver-of-Skulls](https://bg3.wiki/wiki/Shining_Staver-of-Skulls) Now has a permanent Light cantrip effect to a range of 7.5 m (25 ft).

### Effect changes

- [Arcane Charge](https://bg3.wiki/wiki/Arcane_Charge) has been significantly reworked.
  - Previously it provided bonus damage equal to your [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) to *all* damage against [Threatened](https://bg3.wiki/wiki/Threatened) targets. It also imposed a 50% [movement speed](https://bg3.wiki/wiki/Movement_speed) penalty while it was active.
  - Now, it provides 2 bonus damage to spells against threatened targets. There is no movement speed penalty.
  - [Bided Time](https://bg3.wiki/wiki/Bided_Time) now only activates when hit by an enemy melee attack. Previously, it could be triggered by an allied attack (for example, if you used a [Mage Hand](https://bg3.wiki/wiki/Mage_Hand) to hit yourself).
- [Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity) has been slightly reworked.
  - It can now stack up to 10 times (up from 7).
  - When taking damage, you lose 2 stacks of Arcane Acuity.
  - This happens with any damage, including self-damage like [Heat](https://bg3.wiki/wiki/Heat). This means that Heat items and [Hat of Fire Acuity](https://bg3.wiki/wiki/Hat_of_Fire_Acuity) may not work very well together.
- [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb) has been slightly reworked.
  - It can now stack up to 10 times (up from 7).
  - When an affected entity makes an attack roll (whether it hits or misses), 2 stacks will be removed.
  - [Luminous Armour](https://bg3.wiki/wiki/Luminous_Armour) previously had a bug where it could exceed the normal stack limit. This has been fixed.
- [Mental Fatigue](https://bg3.wiki/wiki/Mental_Fatigue) has been significantly reworked.
  - It can now stack up to 7 times (previously it couldn't stack).
  - When an affected entity fails a mental [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) with at least 5 stacks, they are discharged, dealing 1d4 [Psychic](https://bg3.wiki/wiki/Psychic) damage.
- [Momentum](https://bg3.wiki/wiki/Momentum) can now stack 5 times (up from 4).

### Minor changes

- [Summon Golem Bell](https://bg3.wiki/wiki/Summon_Golem_Bell) now requires an action to use and no longer counts as a "dash" for the purposes of activating items like [Boots of Arcane Bolstering](https://bg3.wiki/wiki/Boots_of_Arcane_Bolstering). Previously, it functioned as a completely free way of activating on-dash items.
- [Eternal Carafe of Wine (Or Sometimes Acid)](https://bg3.wiki/wiki/Eternal_Carafe_of_Wine_(Or_Sometimes_Acid)) now costs a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) to use. Previously, it was a completely free source of [Alcohol](https://bg3.wiki/wiki/Alcohol_(condition)) (or sometimes [Acid](https://bg3.wiki/wiki/Acid_(condition))).
- [Knowledge of the Ages: Wisdom](https://bg3.wiki/wiki/Knowledge_of_the_Ages) now gives [proficiency](https://bg3.wiki/wiki/Proficiency) in [Animal Handling](https://bg3.wiki/wiki/Animal_Handling), [Insight](https://bg3.wiki/wiki/Insight), [Perception](https://bg3.wiki/wiki/Perception), [Medicine](https://bg3.wiki/wiki/Medicine), and [Survival](https://bg3.wiki/wiki/Survival). It used to give proficiency in [Animal Handling](https://bg3.wiki/wiki/Animal_Handling), [History](https://bg3.wiki/wiki/History), [Investigation](https://bg3.wiki/wiki/Investigation), [Nature](https://bg3.wiki/wiki/Nature), and [Religion](https://bg3.wiki/wiki/Religion).
