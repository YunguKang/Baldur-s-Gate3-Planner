---
id: ignorepreviouslypickedentities-spell-flag
title_en: IgnorePreviouslyPickedEntities (spell flag)
section: spells/technical
source_url: https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)
source_revision: 448735
source_lastmod: '2026-11-26T21:47:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# IgnorePreviouslyPickedEntities (spell flag)

**IgnorePreviouslyPickedEntities** is a [spell flag](https://bg3.wiki/wiki/Spell_flag). For spells and other actions that can select multiple targets, this flag determines whether those targets must be distinct. For example, [Scorching Ray](../level-2/scorching-ray.md) does not have this flag which means all of its rays can be targeted at the same creature. On the other hand, [Command](../level-1/command.md) has this flag so a single target cannot be selected twice when upcast.

In general, multi-target damaging actions like Scorching Ray are not restricted with this flag, while multi-target control spells like Command are. However, there are some exceptions such as upcasted [Blindness](../level-2/blindness.md) or [Slow](../level-3/slow.md) (but only when cast at level 4). For these spells, a single target can be chosen multiple times, forcing it to make multiple saving throws against the effect.

While not specifically related to this flag, all spells cast with [Metamagic: Twinned Spell](../../features/passive/metamagic-twinned-spell.md) are similarly restricted to targeting distinct creatures.

## List of actions with IgnorePreviouslyPickedEntities

| Name | Type | Cost/Recharge | Range/Area | Roll | Effect |
|---|---|---|---|---|---|
| [Animal Friendship](../level-1/animal-friendship.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Charmed](../../conditions/charmed.md) |
| [Animate Dead: Flying Ghoul](../level-5/animate-dead-flying-ghoul.md) | Level 5 spell | Action + Level 5 Spell Slot | 3 m (10 ft) | - | Summons [Flying Ghoul (creature)](../../creatures/flying-ghoul-creature.md) |
| [Animate Dead: Flying Ghoul Flock](../level-6/animate-dead-flying-ghoul-flock.md) | Level 6 spell | Action + Level 6 Spell Slot | 9 m (30 ft) | - | Summons [Flying Ghoul (creature)](../../creatures/flying-ghoul-creature.md) |
| [Animate Dead: Ghoul](../level-5/animate-dead-ghoul.md) | Level 5 spell | Action + Level 5 Spell Slot | 3 m (10 ft) | - | Summons [Ghoul (Animate Dead)](../../creatures/ghoul-animate-dead.md) |
| [Animate Dead: Ghoul Pack](../level-6/animate-dead-ghoul-pack.md) | Level 6 spell | Action + Level 6 Spell Slot | 9 m (30 ft) | - | Summons [Ghoul (Animate Dead)](../../creatures/ghoul-animate-dead.md) |
| [Animate Dead: Skeleton](../level-3/animate-dead-skeleton.md) | Level 3 spell | Action + Level 3 Spell Slot | 3 m (10 ft) | - | Summons [Skeleton (Animate Dead)](../../creatures/skeleton-animate-dead.md) |
| [Animate Dead: Skeleton Squad](../level-4/animate-dead-skeleton-squad.md) | Level 4 spell | Action + Level 4 Spell Slot | 9 m (30 ft) | - | Summons [Skeleton (Animate Dead)](../../creatures/skeleton-animate-dead.md) |
| [Animate Dead: Zombie](../level-3/animate-dead-zombie.md) | Level 3 spell | Action + Level 3 Spell Slot | 3 m (10 ft) | - | Summons [Zombie (Animate Dead)](../../creatures/zombie-animate-dead.md) |
| [Bane (spell)](../level-1/bane-spell.md) | Level 1 spell | Action + Level 1 Spell Slot | 9 m (30 ft) | [CHA](../../core-rules/abilities/charisma.md) [Save](../../core-rules/saving-throws.md) | Applies [Bane](../../conditions/bane-condition.md) |
| [Bear's Endurance](../level-2/bears-endurance.md) | Level 2 spell | Action + Level 2 Spell Slot | 1.5 m (5 ft) | - | Applies [Bear's Endurance](../../conditions/bears-endurance-condition.md) |
| [Bless](../level-1/bless.md) | Level 1 spell | Action + Level 1 Spell Slot | 9 m (30 ft) | - | Applies [Bless](../../conditions/bless-condition.md) |
| [Bull's Strength](../level-2/bulls-strength.md) | Level 2 spell | Action + Level 2 Spell Slot | 1.5 m (5 ft) | - | Applies [Bull's Strength](../../conditions/bulls-strength-condition.md) |
| [Cat's Grace](../level-2/cats-grace.md) | Level 2 spell | Action + Level 2 Spell Slot | 1.5 m (5 ft) | - | Applies [Cat's Grace](../../conditions/cats-grace-condition.md) |
| [Charm Person](../level-1/charm-person.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Charmed](../../conditions/charmed.md) |
| [Command](../level-1/command.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) |  |
| [Command: Approach](../level-1/command-approach.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Approach](../../conditions/command-approach-condition.md) |
| [Command: Drop](../level-1/command-drop.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Weapon Dropped!](../../conditions/weapon-dropped.md) |
| [Command: Drop (Undead)](../level-1/command-drop-undead.md) | Level 1 spell | Action[Long rest](../../core-rules/resting.md) | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Weapon Dropped!](../../conditions/weapon-dropped.md) |
| [Command: Flee](../level-1/command-flee.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Flee](../../conditions/command-flee-condition.md) |
| [Command: Flee (Undead)](../level-1/command-flee-undead.md) | Level 1 spell | Action[Long rest](../../core-rules/resting.md) | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Flee](../../conditions/command-flee-condition.md) |
| [Command: Grovel (Undead)](../level-1/command-grovel-undead.md) | Level 1 spell | Action[Long rest](../../core-rules/resting.md) | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Grovel](../../conditions/command-grovel-condition.md) |
| [Command: Grovel](../level-1/command-grovel.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Grovel](../../conditions/command-grovel-condition.md) |
| [Command: Halt](../level-1/command-halt.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Halt](../../conditions/command-halt-condition.md) |
| [Danse Macabre](../level-5/danse-macabre.md) | Level 5 spell | Action[Long rest](../../core-rules/resting.md) | 9 m (30 ft) | - | Summons [Ghoul (Danse Macabre)](../../creatures/ghoul-danse-macabre.md) |
| [Eagle's Splendour](../level-2/eagles-splendour.md) | Level 2 spell | Action + Level 2 Spell Slot | 1.5 m (5 ft) | - | Applies [Eagle's Splendour](../../conditions/eagles-splendour-condition.md) |
| [Enhance Ability](../level-2/enhance-ability.md) | Level 2 spell | Action + Level 2 Spell Slot | 1.5 m (5 ft) | - |  |
| [Fiendish Charm](../level-1/fiendish-charm.md) | Level 1 spell | Action | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Charmed](../../conditions/charmed.md) |
| [Fox's Cunning](../level-2/foxs-cunning.md) | Level 2 spell | Action + Level 2 Spell Slot | 1.5 m (5 ft) | - | Applies [Fox's Cunning](../../conditions/foxs-cunning-condition.md) |
| [Hellfire Curse](../level-1/hellfire-curse.md) | Level 1 spell | Bonus Action | 9 m (30 ft)6 m (20 ft) (Radius) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Hellfire Curse](../../conditions/hellfire-curse-condition.md) |
| [Heroism](../level-1/heroism.md) | Level 1 spell | Action + Level 1 Spell Slot | 1.5 m (5 ft) | - | Applies [Heroism](../../conditions/heroism-condition.md) |
| [Hold Person](../level-2/hold-person.md) | Level 2 spell | Action + Level 2 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Hold Person](../../conditions/hold-person-condition.md) |
| [Hound of Ill Omen](../../features/actions/hound-of-ill-omen.md) | Action | Bonus Action + 3 Sorcery Point[Short rest](../../core-rules/resting.md) | 18 m (60 ft) | - | Summons [Nimbus](../../creatures/nimbus.md) |
| [Invisibility (spell)](../level-2/invisibility-spell.md) | Level 2 spell | Action + Level 2 Spell Slot | 1.5 m (5 ft) | - | Applies [Invisible](../../conditions/invisible.md) |
| [Longstrider](../level-1/longstrider.md) | Level 1 spell | Action + Level 1 Spell Slot | 1.5 m (5 ft) | - | Applies [Longstrider](../../conditions/longstrider-condition.md) |
| [Mantle of Inspiration](../../features/actions/mantle-of-inspiration.md) | Action | Bonus Action + Bardic Inspiration | 9 m (30 ft) | - | Applies [Mantle of Inspiration](../../conditions/mantle-of-inspiration-condition.md) and [Charmed](../../conditions/charmed.md) |
| [Mass Cure Wounds](../level-5/mass-cure-wounds.md) | Level 5 spell | Action + Level 5 Spell Slot | 18 m (60 ft) | - | 3d8 + [Spellcasting modifier](../spells.md) [Healing](../../core-rules/healing.md) |
| [Mind Tax](../../features/actions/mind-tax.md) | Action | Bonus Action[Short rest](../../core-rules/resting.md) | 18 m (60 ft) | - | 1d10 [Psychic](../../core-rules/damage-types/psychic.md)Applies [Temporary Hit Points](../../conditions/temporary-hit-points-8.md) |
| [Mummy's Lullaby](../../features/actions/mummys-lullaby.md) | Action | Action + Level 1 Spell Slot | 18 m (60 ft)6 m (20 ft) (Radius) | - | Applies [Sleeping](../../conditions/sleeping.md) |
| [Owl's Wisdom](../level-2/owls-wisdom.md) | Level 2 spell | Action + Level 2 Spell Slot | 1.5 m (5 ft) | - | Applies [Owl's Wisdom](../../conditions/owls-wisdom-condition.md) |
| [Psionic Suggestion: Drop](../level-1/psionic-suggestion-drop.md) | Level 1 spell | Action | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Weapon Dropped!](../../conditions/weapon-dropped.md) |
| [Psionic Suggestion: Flee](../level-1/psionic-suggestion-flee.md) | Level 1 spell | Action | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Flee](../../conditions/command-flee-condition.md) |
| [Psionic Suggestion: Grovel](../level-1/psionic-suggestion-grovel.md) | Level 1 spell | Action | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Grovel](../../conditions/command-grovel-condition.md) |
| [Psionic Suggestion: Halt](../level-1/psionic-suggestion-halt.md) | Level 1 spell | Action | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Command: Grovel](../../conditions/command-grovel-condition.md) |
| [Psionic Suggestion: Hush](../level-1/psionic-suggestion-hush.md) | Level 1 spell | Action | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Silenced](../../conditions/silenced.md) |
| [Revivify](../level-3/revivify.md) | Level 3 spell | Action + Level 3 Spell Slot | 9 m (30 ft)9 m (30 ft) (Radius) | - |  |
| [Sleep](../level-1/sleep.md) | Level 1 spell | Action + Level 1 Spell Slot | 18 m (60 ft) | - | Applies [Sleeping](../../conditions/sleeping.md) |
| [Slow](../level-3/slow.md) | Level 3 spell | Action + Level 3 Spell Slot | 18 m (60 ft) | [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) | Applies [Slowed](../../conditions/slowed.md) |
| [True Resurrection](../level-9/true-resurrection.md) | Level 9 spell | Action | 9 m (30 ft)9 m (30 ft) (Radius) | - |  |
