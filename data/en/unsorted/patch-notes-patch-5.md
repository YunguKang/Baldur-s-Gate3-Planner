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

Patch 5 released with an enormous changelog featuring major changes like the introduction of [Honour mode](../core-rules/difficulty.md) and new epilogues. It also included hundreds of gameplay changes and fixes and ended with:

> *And many, many more fixes, improvements, tweaks, and labours of love!*

The aim of this article is to document these unlisted fixes, improvements, and tweaks.

## Honour mode

### Action economy

Honour mode features a number of changes to tighten the action economy.

- Extra actions granted through [Hastened](../conditions/hastened-condition.md) or [Elixir of Bloodlust](../items/consumables/elixir-of-bloodlust.md) no longer benefit from [Extra Attack](../features/passive/extra-attack.md).
  - As an example, if you are [Hastened](../conditions/hastened-condition.md) and have [Extra Attack](../features/passive/extra-attack.md), you can attack twice with your first action, but only once with the second action.
  - The extra action from [Action Surge](../features/actions/action-surge.md) still benefits from [Extra Attack](../features/passive/extra-attack.md).
- [Pact of the Blade](../features/passive/deepened-pact.md) no longer stacks with [Extra Attack](../features/passive/extra-attack.md). Previously, a multiclassed [Warlock](../classes/warlock.md) with any martial class could get 3 attacks per action, and earlier than [Fighter](../classes/fighter.md)'s [Improved Extra Attack](../features/passive/improved-extra-attack.md).

These changes more closely match [the rules used in the tabletop game](../core-rules/d-and-d-5e-rule-changes.md).

Furthermore, [Mind Sanctuary](../features/illithid-powers/mind-sanctuary.md) in Honour Mode merely [hastens](../conditions/hastened-condition.md) characters within it, rather than allowing them to use actions and bonus actions interchangeably.

### Simplification of damage mechanics

> See [damage mechanics](../core-rules/damage-mechanics.md) for details.

The interaction between different damage boosts can lead to unexpected (and exploitable) behavior. In particular, damage riders could get applied numerous times in a single attack with damage rider sources (DRS) causing the attack to deal much more damage than expected.

Honour mode makes sweeping changes to many items and effects to stop damage boosts from interacting with each other. Now, all (or most) damage bonuses are well-behaved and do not interact with each other. This essentially eliminated DRS as a concept in Honour mode. Many builds centered around exploiting DRS mechanics to deal hundreds (even thousands) of damage per round will not work in Honour mode.

In particular, the changes are:

- [Phalar Aluve: Shriek](../features/actions/phalar-aluve-shriek.md) no longer creates a separate damage instance (DRS) for every damage source. Instead, it adds bonus damage to each damage source.
- [Tavern Brawler](../features/passive/tavern-brawler.md) no longer creates a separate damage instance on throws.
- The weapons [Assassin's Touch](../equipment/weapons/assassins-touch.md), [Deep Delver](../equipment/weapons/deep-delver.md), [Dragon's Grasp](../equipment/weapons/dragons-grasp.md), [Exterminator's Axe](../equipment/weapons/exterminators-axe.md), [Firestoker](../equipment/weapons/firestoker.md), [Shortsword of First Blood](../equipment/weapons/shortsword-of-first-blood.md), [Blooded Greataxe](../equipment/weapons/blooded-greataxe.md), [Render of Mind and Body](../equipment/weapons/render-of-mind-and-body.md), [Sword of Life Stealing](../equipment/weapons/sword-of-life-stealing.md), [Crimson Mischief](../equipment/weapons/crimson-mischief.md), [Duellist's Prerogative](../equipment/weapons/duellists-prerogative.md), and [Rat Bat](../equipment/weapons/rat-bat.md) all have had their DRS bonus damage removed and replaced with ordinary damage boosts.
- The abilities [Sneak Attack](../disambiguation/sneak-attack-disambiguation.md), [Colossus Slayer](../features/passive/colossus-slayer.md), [Divine Smite](../features/actions/divine-smite.md), [Divine Strike](../features/actions/divine-strike.md) have added checks to ensure that they do not receive extra bonus damage that should only be applied to the base attack.[*verify*]
- The on-jump AOE damage effect of the [Hamarhraft](../equipment/weapons/hamarhraft.md) does not get *any* other damage riders added. It is a flat 1d4.[*verify*]

### Item rarity and price changes

Several items have had their rarities changed for Honour mode. These are:

- [Martial Exertion Gloves](../equipment/handwear/martial-exertion-gloves.md): Rarity: Rare / Very rare (Honour mode only)
- [Caustic Band](../equipment/rings/caustic-band.md): Rarity: Uncommon / Very rare (Honour mode only)
- [Returning Pike](../equipment/weapons/returning-pike.md): Rarity: Uncommon / Rare (Honour mode only)
- [Ring of Flinging](../equipment/rings/ring-of-flinging.md): Rarity: Uncommon / Rare (Honour mode only)
  - Previously it was always Rare, but now it is Uncommon outside of Honour mode.
- [Pearl of Power Amulet](../equipment/amulets/pearl-of-power-amulet.md): Rarity: Uncommon / Rare (Honour mode only)
- [The Shadespell Circlet](../equipment/headwear/the-shadespell-circlet.md): Rarity: Uncommon / Rare (Honour mode only)

Additionally, around 100 items have had their prices adjusted, sometimes significantly. Some examples include:

- [Evasive Shoes](../equipment/footwear/evasive-shoes.md): Price: 95 gp / 1050 gp (Honour mode only)
- [Fistbreaker Helm](../equipment/headwear/fistbreaker-helm.md): Price: 60 gp / 420 gp (Honour mode only)
- [The Whispering Promise](../equipment/rings/the-whispering-promise.md): Price: 40 gp / 85 gp (Honour mode only)

### Miscellaneous balance changes

- [Perilous Stakes](../features/illithid-powers/perilous-stakes.md) can only target allies. No more applying easy damage [vulnerability](../core-rules/resistances.md) to enemies.

## Universal changes

The following are changes that apply to all difficulties and modes.

### Spell changes

- The range of [Heal](../spells/level-6/heal.md) increased from Range: 1.5 m (5 ft) to Range: 18 m (60 ft).
- [Otiluke's Resilient Sphere](../spells/level-4/otilukes-resilient-sphere.md) can now only be cast on targets of size large or smaller.
- [Wall of Ice](../spells/level-6/wall-of-ice.md) now correctly deals its 10d6 [Cold](../core-rules/damage-types/cold.md) damage explosion when broken. Previously, the only damage dealt was by the lingering cold air.
- Lockpicking and disarming traps now breaks [Invisible](../conditions/invisible.md) and has a chance to break [Greater Invisibility](../conditions/greater-invisibility-condition.md).[*verify*]
- [Find Familiar](../spells/level-1/find-familiar.md) can now be cast only once per short rest

### Ability changes

- [Primal Stampede](../features/actions/primal-stampede.md) now allows a Constitution saving throw to avoid [Prone](../conditions/prone.md). The DC is 10 + Strength modifier.
- [Aspect of the Beast (Chimpanzee)](https://bg3.wiki/wiki/Aspect_of_the_Beast_(Chimpanzee)) now has a Constitution saving throw to avoid being [Blinded](../conditions/blinded.md). The DC is 8 + [proficiency bonus](../core-rules/proficiency.md) + Dexterity modifier.

### Item changes

- Stacks of [Rhapsody](../equipment/weapons/rhapsody.md)'s Scarlet Remittance are now only gained by killing enemies. Previously, you could easily max the stacks by destroying inanimate objects like crates.
- [Diadem of Arcane Synergy](../equipment/headwear/diadem-of-arcane-synergy.md) now only gives [Arcane Synergy](../conditions/arcane-synergy.md) when you inflict an effect on an enemy ([Threatened](../conditions/threatened.md) doesn't count). Previously, it would activate whenever you inflicted any effect on anything.
- [Shining Staver-of-Skulls](../equipment/weapons/shining-staver-of-skulls.md) Now has a permanent Light cantrip effect to a range of 7.5 m (25 ft).

### Effect changes

- [Arcane Charge](../conditions/arcane-charge.md) has been significantly reworked.
  - Previously it provided bonus damage equal to your [proficiency bonus](../core-rules/proficiency.md) to *all* damage against [Threatened](../conditions/threatened.md) targets. It also imposed a 50% [movement speed](../core-rules/resources.md) penalty while it was active.
  - Now, it provides 2 bonus damage to spells against threatened targets. There is no movement speed penalty.
  - [Bided Time](../equipment/armour/bided-time.md) now only activates when hit by an enemy melee attack. Previously, it could be triggered by an allied attack (for example, if you used a [Mage Hand](../spells/level-0/mage-hand.md) to hit yourself).
- [Arcane Acuity](../conditions/arcane-acuity.md) has been slightly reworked.
  - It can now stack up to 10 times (up from 7).
  - When taking damage, you lose 2 stacks of Arcane Acuity.
  - This happens with any damage, including self-damage like [Heat](../conditions/heat.md). This means that Heat items and [Hat of Fire Acuity](../equipment/headwear/hat-of-fire-acuity.md) may not work very well together.
- [Radiating Orb](../conditions/radiating-orb.md) has been slightly reworked.
  - It can now stack up to 10 times (up from 7).
  - When an affected entity makes an attack roll (whether it hits or misses), 2 stacks will be removed.
  - [Luminous Armour](../equipment/armour/luminous-armour.md) previously had a bug where it could exceed the normal stack limit. This has been fixed.
- [Mental Fatigue](../conditions/mental-fatigue.md) has been significantly reworked.
  - It can now stack up to 7 times (previously it couldn't stack).
  - When an affected entity fails a mental [Saving Throw](../core-rules/saving-throws.md) with at least 5 stacks, they are discharged, dealing 1d4 [Psychic](../core-rules/damage-types/psychic.md) damage.
- [Momentum](../conditions/momentum.md) can now stack 5 times (up from 4).

### Minor changes

- [Summon Golem Bell](../items/other/summon-golem-bell.md) now requires an action to use and no longer counts as a "dash" for the purposes of activating items like [Boots of Arcane Bolstering](../equipment/footwear/boots-of-arcane-bolstering.md). Previously, it functioned as a completely free way of activating on-dash items.
- [Eternal Carafe of Wine (Or Sometimes Acid)](../items/consumables/eternal-carafe-of-wine-or-sometimes-acid.md) now costs a [Bonus Action](../core-rules/resources.md) to use. Previously, it was a completely free source of [Alcohol](../conditions/alcohol-condition.md) (or sometimes [Acid](../conditions/acid-condition.md)).
- [Knowledge of the Ages: Wisdom](../features/actions/knowledge-of-the-ages.md) now gives [proficiency](../core-rules/proficiency.md) in [Animal Handling](../core-rules/skills/animal-handling.md), [Insight](../core-rules/skills/insight.md), [Perception](../core-rules/skills/perception.md), [Medicine](../core-rules/skills/medicine.md), and [Survival](../core-rules/skills/survival.md). It used to give proficiency in [Animal Handling](../core-rules/skills/animal-handling.md), [History](../core-rules/skills/history.md), [Investigation](../core-rules/skills/investigation.md), [Nature](../core-rules/skills/nature.md), and [Religion](../core-rules/skills/religion.md).
