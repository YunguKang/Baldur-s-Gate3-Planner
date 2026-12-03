---
id: isharmful-spell-flag
title_en: IsHarmful (spell flag)
section: spells/technical
source_url: https://bg3.wiki/wiki/IsHarmful_(spell_flag)
source_revision: 449174
source_lastmod: '2026-11-26T20:48:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# IsHarmful (spell flag)

**IsHarmful** is a [spell flag](https://bg3.wiki/wiki/Spell_flag) which indicates whether an action is considered harmful in certain contexts. This flag is checked primarily by [Sanctuary](../../conditions/sanctuary-condition.md), [Charmed](../../conditions/charmed.md), and [Panache: Disadvantage](../../conditions/panache-disadvantage.md) to determine which actions should break these conditions.

This flag does not necessarily affect how a neutral NPC will react to an action. There are spells like [Contagion](../level-5/contagion.md) which are tagged as harmful, but *do not* provoke a response when used on an NPC.

Some actions or game-internal effects lack the `IsHarmful` flag despite dealing damage to a creature, meaning that they don't break the [Charmed](../../conditions/charmed.md) and [Panache: Disadvantage](../../conditions/panache-disadvantage.md) effects and can be used despite [Sanctuary](../../conditions/sanctuary-condition.md) on the target. Known examples of this include:

Generic:

- [Acid Breath](../../features/actions/acid-breath.md) - All Dragonborn Breath abilities, but not Starry Dragon's Dazzling Breath.
- [Blade Barrier](../level-6/blade-barrier.md)
- [Blight](../level-4/blight.md)
- [Call Lightning](../level-3/call-lightning.md)
- [Chain Lightning](../level-6/chain-lightning.md)
- [Evard's Black Tentacles](../level-4/evards-black-tentacles.md)
- [Glyph of Warding](../level-3/glyph-of-warding.md)
- [Hellcrawler](../../features/actions/hellcrawler.md)
- [Hunger of Hadar](../level-3/hunger-of-hadar.md)
- [Ice Storm](../level-4/ice-storm.md)
- [Moonbeam](../level-2/moonbeam.md)
- [Psionic Backlash](../../features/illithid-powers/psionic-backlash.md)
- [Radiance of the Dawn](../../features/actions/radiance-of-the-dawn.md)
- [Thorn Whip](../level-0/thorn-whip.md) (and [Sorrowful Lash](../level-0/sorrowful-lash.md))
- [Wall of Fire](../level-4/wall-of-fire.md)
- [Wall of Ice](../level-6/wall-of-ice.md)
- [Wall of Thorns](../level-6/wall-of-thorns.md)

Damaging Statuses:

- [Armour of Agathys](../level-1/armour-of-agathys.md)
- [Beckoning Darkness](../level-4/beckoning-darkness.md)
- [Blazing Retaliation](../../features/actions/blazing-retaliation.md)
- [Fire Shield](../level-4/fire-shield.md)
- [Heat Metal: Reapply Damage](../level-2/heat-metal-reapply-damage.md)
- [Phantasmal Killer](../level-4/phantasmal-killer.md) - Only the damage application; the spell itself has `IsHarmful`.

[Wild Shape](../../features/actions/wild-shape.md):

- [Burrow (Earth Myrmidon)](../../features/actions/burrow-earth-myrmidon.md)
- [Corrosive Spit](../../features/actions/corrosive-spit.md) (Dilophosaurus)
- [Crushing Flight (Owlbear Wild Shape)](../../features/actions/crushing-flight-owlbear-wild-shape.md)
- [Explosive Icicle](../../features/actions/explosive-icicle.md) (Water Myrmidon)
- [Pounce (Dilophosaurus)](../../features/actions/pounce-dilophosaurus.md)
- [Pounce (Panther)](../../features/actions/pounce-panther.md)
- [Raging Vortex](../../features/actions/raging-vortex.md) (Air Myrmidon)
- [Sludgy Sling](../../features/actions/sludgy-sling.md) (Earth Myrmidon)

[Summons](../../disambiguation/summon.md):

- [Burrow (Earth Myrmidon)](../../features/actions/burrow-earth-myrmidon.md)
- [Death Burst (Cold)](../../features/actions/death-burst-cold.md) (Ice Mephit)
- [Death Burst (Mud)](../../features/actions/death-burst-mud.md) (Mud Mephit)
- [Erupting Cinder](../../features/actions/erupting-cinder.md) (Fire Elemental)
- [Explosive Icicle](../../features/actions/explosive-icicle.md) (Water Myrmidon)
- [Gushing Air](../../features/actions/gushing-air.md) (Air Elemental)
- [Mud Fling](../../features/actions/mud-fling.md) (Mud Mephit)
- [Primordial Gales](../../features/actions/primordial-gales.md) (Air Elemental)
- [Raging Vortex](../../features/actions/raging-vortex.md) (Air Myrmidon)
- [Seismic Strike](../../features/actions/seismic-strike.md) (Earth Elemental)
- [Sludgy Sling](../../features/actions/sludgy-sling.md) (Earth Myrmidon)
- [Sting (Imp)](../../features/actions/sting-imp.md)
- [Synaptic Discharge (Us)](../../features/actions/synaptic-discharge-us.md)

NPC abilities:

- [Life Drain](../../features/actions/life-drain.md)
- [Life Drain (Dark Justiciar)](../level-4/life-drain-dark-justiciar.md)
- [Jealous Avarice](../../features/actions/jealous-avarice.md)
- [Mystic Carrion's Vile Curse](../level-6/mystic-carrions-vile-curse.md)
- [Overwhelming Grief](../level-4/overwhelming-grief.md)
- [Sharp Rock](../../features/actions/sharp-rock.md)
- [Synaptic Discharge](../../features/actions/synaptic-discharge.md)
- [Throw Stone](../../features/actions/throw-stone.md)
- [Wounding Ray](../level-3/wounding-ray.md)

## List of actions with IsHarmful

| Name | Type | Cost/Recharge | Range/Area | Roll | Effect |
|---|---|---|---|---|---|
| [Abjure Enemy](../../features/actions/abjure-enemy.md) | Action | Action + Channel Oath Charge | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Abjure Enemy: Frightened](../../conditions/abjure-enemy-frightened.md) and [Abjure Enemy: Slow](../../conditions/abjure-enemy-slow.md) |
| [Absorb Intellect](../../features/illithid-powers/absorb-intellect.md) | Action | Action[Short rest](../../core-rules/resting.md) | 9 m (30 ft) | [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) | 1d8 [Healing](../../core-rules/healing.md) (On initial application)+ 2d8 [Healing](../../core-rules/healing.md) (After 1 turn)+ 3d8 [Healing](../../core-rules/healing.md) (After 2 turns)+ 4d8 [Healing](../../core-rules/healing.md) (After 3 turn)Applies [Absorbed Intellect](../../conditions/absorbed-intellect-stage-1.md) |
| [Acid Splash](../level-0/acid-splash.md) | Cantrip | Action | 18 m (60 ft)2 m (7 ft) (Radius) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 1d6 [Acid](../../core-rules/damage-types/acid.md) ([Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to negate) |
| [Acidic Regurgitation](../../features/actions/acidic-regurgitation.md) | Action | ActionPer turn | 4 m (13 ft) | [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 6d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Acid](../../core-rules/damage-types/acid.md)Applies [Moderately Inebriated](../../conditions/moderately-inebriated.md) |
| [Activate Witch Bolt](../level-0/activate-witch-bolt.md) | Cantrip | Action | 30 m (100 ft) | - | 1d12 [Lightning](../../core-rules/damage-types/lightning.md) |
| [Adhesive Whip](../../features/actions/adhesive-whip.md) | Action | Bonus Action | 15 m (50 ft) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | Applies [Prone](../../conditions/prone.md) |
| [Animus Screech](../../features/actions/animus-screech.md) | Action | Action | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | 4d6 [Psychic](../../core-rules/damage-types/psychic.md)Applies [Confused](../../conditions/confused.md) |
| [Arabella's Shadow Entangle](../level-1/arabellas-shadow-entangle.md) | Level 1 spell | Action | 18 m (60 ft) | [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) |  |
| [Arcane Shot: Banishing Arrow](../../features/actions/arcane-shot-banishing-arrow.md) | Weapon action | Action + Arcane Arrow | Weapon | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damageApplies [Banished](../../conditions/banished.md) |
| [Arcane Shot: Beguiling Arrow](../../features/actions/arcane-shot-beguiling-arrow.md) | Weapon action | Action + Arcane Arrow | Weapon | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 2d6 [Psychic](../../core-rules/damage-types/psychic.md)Applies [Charmed](../../conditions/charmed.md) |
| [Arcane Shot: Bursting Arrow](../../features/actions/arcane-shot-bursting-arrow.md) | Weapon action | Action + Arcane Arrow | Weapon5 m (17 ft) (Radius) | Ranged Weapon [Attack Roll](../../core-rules/attacks.md) | Normal weapon damage+ 2d6 [Force](../../core-rules/damage-types/force.md) |
| [Arcane Shot: Enfeebling Arrow](../../features/actions/arcane-shot-enfeebling-arrow.md) | Weapon action | Action + Arcane Arrow | Weapon | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md)Applies [Feeble](../../conditions/feeble.md) |
| [Arcane Shot: Grasping Arrow](../../features/actions/arcane-shot-grasping-arrow.md) | Weapon action | Action + Arcane Arrow | Weapon | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 2d6 [Poison](../../core-rules/damage-types/poison.md)+ 2d6 [Slashing](../../core-rules/damage-types/slashing.md) (Per turn when moving)Applies [Grasping Arrow: Entangled](../../conditions/grasping-arrow-entangled.md) |
| [Arcane Shot: Piercing Arrow](../../features/actions/arcane-shot-piercing-arrow.md) | Weapon action | Action + Arcane Arrow | Self10 m (33 ft) (Line) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 1d6 [Weapon](../../equipment/weapons/weapons.md) |
| [Arcane Shot: Seeking Arrow](../../features/actions/arcane-shot-seeking-arrow.md) | Weapon action | Action + Arcane Arrow | Weapon | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 1d6 [Force](../../core-rules/damage-types/force.md)Applies [Faerie Fire](../../conditions/faerie-fire-condition.md) |
| [Arcane Shot: Shadow Arrow](../../features/actions/arcane-shot-shadow-arrow.md) | Weapon action | Action + Arcane Arrow | Weapon | Ranged Weapon [Attack Roll](../../core-rules/attacks.md)[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 2d6 [Psychic](../../core-rules/damage-types/psychic.md)Applies [Blinded](../../conditions/blinded.md) |
| [Archer's Eye](../../features/actions/archers-eye.md) | Weapon action | Action | 18 m (60 ft) | [Attack Roll](../../core-rules/attacks.md) | Normal weapon damage |
| [Arms of Hadar](../level-1/arms-of-hadar.md) | Level 1 spell | Action + Level 1 Spell Slot | Self3 m (10 ft) (Radius) | [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md)Applies [Arms of Hadar](../../conditions/arms-of-hadar-condition.md) |
| [Arrow of Ice (trap)](../../features/actions/arrow-of-ice-trap.md) | Action | - | 18 m (60 ft) | [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) | 2d4 [Cold](../../core-rules/damage-types/cold.md) |
| [Ascendant Bite](../../features/actions/ascendant-bite.md) | Action | Bonus Action[Short rest](../../core-rules/resting.md) | 1.5 m (5 ft) | - | 6d6 [Necrotic](../../core-rules/damage-types/necrotic.md) (to target)6d6 [Healing](../../core-rules/healing.md) (to self)Applies [Happy](../../conditions/happy.md) and [Bloodless](../../conditions/bloodless.md) |
| [Backbreaker](../../features/actions/backbreaker.md) | Weapon action | Action[Short rest](../../core-rules/resting.md) | Weapon | Melee Weapon [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 1d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)Applies [Prone](../../conditions/prone.md) |
| [Bad Omen](../../features/actions/bad-omen.md) | Action | ActionPer turn | 9 m (30 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | 2d8 [Piercing](../../core-rules/damage-types/piercing.md)Applies [Curse of the Dire Raven](../../conditions/curse-of-the-dire-raven.md) |
| [Bane (spell)](../level-1/bane-spell.md) | Level 1 spell | Action + Level 1 Spell Slot | 9 m (30 ft) | [CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) | Applies [Bane](../../conditions/bane-condition.md) |
| [Bane's Wrath](../level-4/banes-wrath.md) | Level 4 spell | Action | 1.5 m (5 ft) | Melee Weapon [Attack Roll](../../core-rules/attacks.md)[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Normal weapon damage+ 6d6 [Psychic](../../core-rules/damage-types/psychic.md)Applies [Frightened](../../conditions/frightened.md) |
| [Banishing Smite (Melee)](../level-5/banishing-smite-melee.md) | Level 5 spell | Action + Bonus Action + Level 5 Spell Slot | Weapon | Melee Weapon [Attack Roll](../../core-rules/attacks.md) | Normal weapon damage+ 5d10 [Force](../../core-rules/damage-types/force.md)Applies [Banished](../../conditions/banished.md) |
| [Banishing Smite (Ranged)](../level-5/banishing-smite-ranged.md) | Level 5 spell | Action + Bonus Action + Level 5 Spell Slot | Weapon | Ranged Weapon [Attack Roll](../../core-rules/attacks.md) | Normal weapon damage+ 5d10 [Force](../../core-rules/damage-types/force.md)Applies [Banished](../../conditions/banished.md) |
| [Barbed Vine](../../features/actions/barbed-vine.md) | Action | Action | 6 m (20 ft) | [Attack Roll](../../core-rules/attacks.md) | 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md) |
| [Beak Attack (Dire Raven)](../../features/actions/beak-attack-dire-raven.md) | Action | Action | 1.5 m (5 ft) | Melee Unarmed [Attack Roll](../../core-rules/attacks.md) | 2d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md) |
| [Beak Attack (Shadow-Cursed Raven)](../../features/actions/beak-attack-shadow-cursed-raven.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | 1d6 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md) |
| [Beak Attack (Raven Familiar)](../../features/actions/beak-attack-raven-familiar.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | 1 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md) |
| [Bestow Curse](../level-3/bestow-curse.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) |  |
| [Bestow Curse: Additional Damage](../level-3/bestow-curse-additional-damage.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) (Per attack from the caster)Applies [Cursed: Additional Damage](../../conditions/cursed-additional-damage.md) |
| [Bestow Curse: Attack Disadvantage](../level-3/bestow-curse-attack-disadvantage.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Cursed: Attack Disadvantage](../../conditions/cursed-attack-disadvantage.md) |
| [Bestow Curse: Charisma Disadvantage](../level-3/bestow-curse-charisma-disadvantage.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Cursed: Charisma](../../conditions/cursed-charisma.md) |
| [Bestow Curse: Constitution Disadvantage](../level-3/bestow-curse-constitution-disadvantage.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Cursed: Constitution](../../conditions/cursed-constitution.md) |
| [Bestow Curse: Dexterity Disadvantage](../level-3/bestow-curse-dexterity-disadvantage.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Cursed: Dexterity](../../conditions/cursed-dexterity.md) |
| [Bestow Curse: Dread](../level-3/bestow-curse-dread.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Cursed: Dread](../../conditions/cursed-dread.md) |
| [Bestow Curse: Intelligence Disadvantage](../level-3/bestow-curse-intelligence-disadvantage.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Cursed: Intelligence](../../conditions/cursed-intelligence.md) |
| [Bestow Curse: Strength Disadvantage](../level-3/bestow-curse-strength-disadvantage.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Cursed: Strength](../../conditions/cursed-strength.md) |
| [Bestow Curse: Wisdom Disadvantage](../level-3/bestow-curse-wisdom-disadvantage.md) | Level 3 spell | Action + Level 3 Spell Slot | 1.5 m (5 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Cursed: Wisdom](../../conditions/cursed-wisdom.md) |
| [Bite (Badger)](../../features/actions/bite-badger.md) | Action | Action | 1.5 m (5 ft) | Melee Unarmed [Attack Roll](../../core-rules/attacks.md) | 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md) |
| [Bite (Worg)](../../features/actions/bite-worg.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | 4d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md) |
| [Bite (Mimic)](../../features/actions/bite-mimic.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md)[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) | 2d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)Applies [Weapon Stolen!](../../conditions/weapon-stolen.md) |
| [Bite (Mother's Loathing)](../../features/actions/bite-mothers-loathing.md) | Action | ActionOnce per turn | 1.5 m (5 ft) | Melee Unarmed [Attack Roll](../../core-rules/attacks.md) | 2d4 [Piercing](../../core-rules/damage-types/piercing.md) |
| [Bite (Bulette)](../../features/actions/bite-bulette.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | 4d12 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)Applies [Acid](../../conditions/acid-condition.md) |
| [Bite (Alioramus)](../../features/actions/bite-alioramus.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md)[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 2d4 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)Applies [Bleeding](../../conditions/bleeding.md) and [Gaping Wounds](../../conditions/gaping-wounds.md) |
| [Bite (Cloaker)](../../features/actions/bite-cloaker.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | 3d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)Applies [Gaping Wounds](../../conditions/gaping-wounds.md) |
| [Bite (Vampire Spawn)](../../features/actions/bite-vampire-spawn.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | 1d6 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md)Applies [Blood-Sapped](../../conditions/blood-sapped.md) |
| [Bite (Ghost Dogs)](../../features/actions/bite-ghost-dogs.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md) | 3d6 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Necrotic](../../core-rules/damage-types/necrotic.md) |
| [Bite (Spider)](../../features/actions/bite-spider.md) | Action | Action | 1.5 m (5 ft) | [Attack Roll](../../core-rules/attacks.md)[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) | 1 [Piercing](../../core-rules/damage-types/piercing.md)+ 1d4 [Poison](../../core-rules/damage-types/poison.md) (On failed save) |

[View all](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=spell_flags+HOLDS+%22IsHarmful%22&order_by=name&format=template&offset=50&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)
