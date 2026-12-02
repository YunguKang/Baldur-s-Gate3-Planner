---
id: conditions
title_en: Conditions
section: core-rules
source_url: https://bg3.wiki/wiki/Conditions
source_revision: 447208
source_lastmod: '2026-11-26T21:47:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Conditions

**Conditions** are changes in a character's status, both beneficial and harmful. They can be imposed by certain [Spells](../spells/spells.md), class features, surfaces and other environmental hazards, etc. Many conditions are temporary, and some can be removed with the right spell or potion.

## Stack ID

All conditions have a stack ID that is not visible in-game. Two conditions with the same stack ID cannot be applied at the same time. For example, it is not possible to have [Hastened](../conditions/hastened-condition.md), and [Celestial Haste](../conditions/celestial-haste-condition.md) and [Haste Spores](../conditions/haste-spores-condition.md) at the same time since they all have the stack ID `HASTE`. What happens the same condition and / or stack ID is applied again is determined by the combination of [stack type](conditions.md) and [stack priority](conditions.md) of the conditions which are to be applied.

## Stack type

Stack type determines what happens when a condition is applied when that same condition or a condition with the same stack ID is already present. It resolves which condition applies or remains if multiple conditions of the same stack ID are brought upon a creature, and determines which conditions can be added on top of each other for increased duration.

There are four different stack types:

- **Stack**: The new condition is applied separately, allowing multiple instances of the same condition.
- **Ignore**: The new condition is not applied, and the present stays as it is, keeping its current duration. Often used by equipment variation of conditions, e.g., if a character has [Barkskin](../conditions/barkskin-condition.md) until long rest and equips the [Barkskin Armour](../equipment/armour/barkskin-armour.md), the condition from the armour does not replace the one they have until long rest.
- **Overwrite**: The present condition is replaced by the new one. For example, if a character has [Hastened](../conditions/hastened-condition.md) from drinking a [Potion of Speed](../items/consumables/potion-of-speed.md) and drinks another one, it replaces the condition they currently have, immediately making them [Lethargic](../conditions/lethargic.md).
- **Additive**: The duration of the new condition is added onto the duration of the already present condition. So if a creature has 1 turn of [Radiating Orb](../conditions/radiating-orb.md) remaining and receives it again for 2 turns, it then has 3 turns remaining.

## Duration

The duration of a condition is determined by the source the condition is applied from. Some conditions do not have durations. These may be conditions which are active based on something else, like a passive feature or standing near something. The condition [Lightly Obscured](../conditions/lightly-obscured.md) is a condition that does not have a duration. Instead it is automatically applied if a creature is [Hiding](../conditions/hiding.md) in a place with scant lighting, and is automatically removed when hiding ends. There are also conditions that do not lose duration over time. These may be conditions that lose duration as a result of something else, like [Arcane Ward](../conditions/arcane-ward-condition.md) which loses duration when its bearer is hit. Conditions also do not lose duration if a character is in in dialogue or a cutscene. However, this only counts for characters that are actually part of the dialogue/cutscene, not just listening in.

### Tick type

Tick type determines when a condition reduces its remaining duration and applies its effects. Most of the time this is either at the start or end of an affected creature's turn. When a party member is outside [turn-based mode](turn-based-mode.md) or combat mode, one turn is 6 seconds. Tick type is not displayed in-game, but it can be particularly important for short duration effects.

> See also: [Status properties/TickingWithSource](../conditions/technical/status-properties-tickingwithsource.md)

The different tick types are:

- **StartTurn**: The condition loses its duration at the start of the creature's turn, which is the default behaviour. Conditions with this tick type effectively last one turn less than their stated duration. For example, a 1 turn duration [Frozen](../conditions/frozen.md) effect (from [Chilled](../conditions/chilled.md)) ends immediately at the start of the frozen creature's turn without disabling it for a single turn. A 2 turn [Frozen](../conditions/frozen.md) effect (from [Encrusted with Frost](../conditions/encrusted-with-frost.md)) effectively lasts only for 1 turn for the same reason.
- **EndTurn**: The condition loses its duration at the end of the creature's turn. An example of this is [Blade Ward](../conditions/blade-ward-condition.md). If a creature applies a condition like this to itself that lasts for 1 turn it loses the condition as soon as it ends its turn, for example using [Action Surge](../features/actions/action-surge.md).
- **StartRound**: The condition loses its duration at the *start* of the round. The start of the round happens before the first creature in the initiative order starts its turn.
- **EndRound**: The condition loses its duration at the *end* of the round. The end of the round happens after the last creature in the initiative order ends its turn.

## Status properties

Some conditions have special properties that make them behave in different ways such as initiating combat or not losing duration over time.

Here is a list of all Status properties:

| Name | Description |
|---|---|
| [None](../conditions/technical/status-properties-none.md) |  |
| [Performing](../conditions/technical/status-properties-performing.md) |  |
| [InitiateCombat](../conditions/technical/status-properties-initiatecombat.md) |  |
| [BringIntoCombat](../conditions/technical/status-properties-bringintocombat.md) | Upon applying a condition flagged with this tag: the party is forced into combat. |
| [ForceOverhead](../conditions/technical/status-properties-forceoverhead.md) | Displays the condition over the creature's model when applied and removed. |
| [IsChanneled](../conditions/technical/status-properties-ischanneled.md) |  |
| [IsInvulnerable](../conditions/technical/status-properties-isinvulnerable.md) | Creatures with this condition do not take damage. |
| [ExcludeFromPortraitRendering](../conditions/technical/status-properties-excludefromportraitrendering.md) |  |
| [LoseControl](../conditions/technical/status-properties-losecontrol.md) | Suspends player control of the character, skipping their user interface |
| [ForceNeutralInteractions](../conditions/technical/status-properties-forceneutralinteractions.md) |  |
| [PeaceOnly](../conditions/technical/status-properties-peaceonly.md) | Can only be used outside combat. |
| [AllowLeaveCombat](../conditions/technical/status-properties-allowleavecombat.md) | No forced turn-based combat: meaning enemies are still hostile but not actively attacking the party |
| [DisableImmunityOverhead](../conditions/technical/status-properties-disableimmunityoverhead.md) |  |
| [DisableInteractions](../conditions/technical/status-properties-disableinteractions.md) |  |
| [Toggle](../conditions/technical/status-properties-toggle.md) |  |
| [IgnoreResting](../conditions/technical/status-properties-ignoreresting.md) | This condition is not removed after a [long rest](resting.md). |
| [IgnoredByImmobilized](../conditions/technical/status-properties-ignoredbyimmobilized.md) |  |
| [Blind](../conditions/technical/status-properties-blind.md) |  |
| [MultiplyEffectsByDuration](../conditions/technical/status-properties-multiplyeffectsbyduration.md) | The effects of this condition is multiplied by the amount of turns remaining. |
| [TickingWithSource](../conditions/technical/status-properties-tickingwithsource.md) | Duration ticks down on the turn of the condition's source. |
| [DisableOverhead](../conditions/technical/status-properties-disableoverhead.md) | Does not show the condition over the creature's model when applied and removed. |
| [DisableCombatlog](../conditions/technical/status-properties-disablecombatlog.md) | Does not show the condition in the combat log when applied or removed. |
| [DisablePortraitIndicator](../conditions/technical/status-properties-disableportraitindicator.md) | This condition is hidden and does not shown on the creature. |
| [ExecuteFunctorsOnOwner](../conditions/technical/status-properties-executefunctorsonowner.md) |  |
| [IsInvulnerableVisible](../conditions/technical/status-properties-isinvulnerablevisible.md) |  |
| [ApplyToDead](../conditions/technical/status-properties-applytodead.md) | This condition *persists* even if the object/creatures dies, and remains both in death and after resurrection. |
| [GiveExp](../conditions/technical/status-properties-giveexp.md) | Flag used to give the party expierence points upon: resolving a (potential) combat situation |
| [Burning](../conditions/technical/status-properties-burning.md) |  |
| [NonExtendable](../conditions/technical/status-properties-nonextendable.md) |  |
| [FreezeDuration](../conditions/technical/status-properties-freezeduration.md) | This condition does not lose duration over time. |
| [UnavailableInActiveRoll](../conditions/technical/status-properties-unavailableinactiveroll.md) |  |
| [OverheadOnTurn](../conditions/technical/status-properties-overheadonturn.md) | Displays the condition over the creatrues model at the start of their turn. |
| [UnsheathInstrument](../conditions/technical/status-properties-unsheathinstrument.md) |  |
| [IndicateDarkness](../conditions/technical/status-properties-indicatedarkness.md) |  |
| [LoseControlFriendly](../conditions/technical/status-properties-losecontrolfriendly.md) |  |
| [DisableCapabilitiesMessage](../conditions/technical/status-properties-disablecapabilitiesmessage.md) |  |
| [AllowLeaveDisallowJoinCombat](../conditions/technical/status-properties-allowleavedisallowjoincombat.md) |  |

## Condition types

Some conditions have a "type" which indicates how the condition can be removed, prevented, or how it reacts to other actions.

Here are some ways to remove or prevent certain conditions. For a full list of cures and preventions for each condition type, see their articles.

| Type | Representative[1] | Removal | Prevention |
|---|---|---|---|
| [Blinded](../conditions/technical/blinded-status-group.md) | [Blinded](../conditions/blinded.md) | [Heal](../spells/level-6/heal.md) [Lesser Restoration](../spells/level-2/lesser-restoration.md) [Remedial Potion](../items/consumables/remedial-potion.md) [(more)](../conditions/technical/blinded-status-group.md) | [Shar's Spear of Evening](../equipment/weapons/shars-spear-of-evening.md) [Steelwatcher Helmet](../equipment/headwear/steelwatcher-helmet.md) [(more)](../conditions/technical/blinded-status-group.md) |
| [Charmed](../conditions/technical/charmed-status-group.md) | [Charmed](../conditions/charmed.md) | [Dispel Evil And Good: Break Enchantment](../spells/level-5/dispel-evil-and-good-break-enchantment.md) [Stillness of Mind](../features/actions/stillness-of-mind.md) [(more)](../conditions/technical/charmed-status-group.md) | [Beguiling Defences](../features/passive/beguiling-defences.md) [Calm Emotions](../spells/level-2/calm-emotions.md) [Fey Ancestry](../features/passive/fey-ancestry.md) [2] [(more)](../conditions/technical/charmed-status-group.md) |
| [Cursed](../conditions/technical/cursed-status-group.md) | *(none)* | [Greater Restoration](../spells/level-5/greater-restoration.md) [Remove Curse](../spells/level-3/remove-curse.md) [(more)](../conditions/technical/cursed-status-group.md) | [(more)](../conditions/technical/cursed-status-group.md) |
| [Diseased](../conditions/technical/diseased-status-group.md) | *(none)* | [Heal](../spells/level-6/heal.md) [Lay on Hands](../features/actions/lay-on-hands.md) [Lesser Restoration](../spells/level-2/lesser-restoration.md) [(more)](../conditions/technical/diseased-status-group.md) | [Divine Health](../features/passive/divine-health.md) [Purity of Body](../features/passive/purity-of-body.md) [(more)](../conditions/technical/diseased-status-group.md) |
| [Frightened](../conditions/technical/frightened-status-group.md) | [Frightened](../conditions/frightened.md) | [Dispel Evil and Good](../spells/level-5/dispel-evil-and-good.md) [Stillness of Mind](../features/actions/stillness-of-mind.md) [(more)](../conditions/technical/frightened-status-group.md) | [Aura of Courage](../features/actions/aura-of-courage.md) [Calm Emotions](../spells/level-2/calm-emotions.md) [Heroism](../spells/level-1/heroism.md) [Nature's Ward](../features/passive/natures-ward.md) [3] [(more)](../conditions/technical/frightened-status-group.md) |
| [Incapacitated](../conditions/technical/incapacitated-status-group.md) | [Incapacitated](../conditions/incapacitated-condition.md) | [(more)](../conditions/technical/incapacitated-status-group.md) | [(more)](../conditions/technical/incapacitated-status-group.md) |
| [Paralyzed](../conditions/technical/paralyzed-status-group.md) | [Paralysed](../conditions/paralysed.md) | [Arrow of Salving](../items/consumables/arrow-of-salving.md) [Lesser Restoration](../spells/level-2/lesser-restoration.md) [(more)](../conditions/technical/paralyzed-status-group.md) | [Elixir of Guileful Movement](../items/consumables/elixir-of-guileful-movement.md) [Ring of Free Action](../equipment/rings/ring-of-free-action.md) [Freedom of Movement](../spells/level-4/freedom-of-movement.md) [(more)](../conditions/technical/paralyzed-status-group.md) |
| [Petrified](../conditions/technical/petrified-status-group.md) | [Petrified](../conditions/petrified.md) | [Basilisk Oil](../items/consumables/basilisk-oil.md) [Greater Restoration](../spells/level-5/greater-restoration.md) [(more)](../conditions/technical/petrified-status-group.md) |  |
| [Poisoned](../conditions/technical/poisoned-status-group.md) | [Poisoned](../conditions/poisoned.md) | [Antidote](../items/consumables/antidote.md) [Lay on Hands](../features/actions/lay-on-hands.md) [Lesser Restoration](../spells/level-2/lesser-restoration.md) [(more)](../conditions/technical/poisoned-status-group.md) | [Elixir of Poison Resistance](../items/consumables/elixir-of-poison-resistance.md) [Protection from Poison](../spells/level-2/protection-from-poison.md)[2] [Purity of Body](../features/passive/purity-of-body.md) [(more)](../conditions/technical/poisoned-status-group.md) |
| [Polymorphed](../conditions/technical/polymorphed-status-group.md) | [Polymorphed](../conditions/polymorphed.md) | Losing all your [hit points](hit-points.md) [(more)](../conditions/technical/polymorphed-status-group.md) | [Immutable Form](../features/passive/immutable-form.md) [(more)](../conditions/technical/polymorphed-status-group.md) |
| [Prone](../conditions/technical/prone-status-group.md) | [Prone](../conditions/prone.md) | [Help](../features/actions/help.md) [(more)](../conditions/technical/prone-status-group.md) | [(more)](../conditions/technical/prone-status-group.md) |
| [Restrained](../conditions/technical/restrained-status-group.md) | [Restrained](../conditions/restrained.md) | [Help](../features/actions/help.md) [(more)](../conditions/technical/restrained-status-group.md) | [Elixir of Guileful Movement](../items/consumables/elixir-of-guileful-movement.md) [Ring of Free Action](../equipment/rings/ring-of-free-action.md) [Freedom of Movement](../spells/level-4/freedom-of-movement.md) [(more)](../conditions/technical/restrained-status-group.md) |
| [Sleeping](../conditions/technical/sg-sleeping.md) | [Sleeping](../conditions/sleeping.md) | [Shove](../features/actions/shove.md) [Prone](../conditions/prone.md) [Wet](../conditions/wet.md) [(more)](../conditions/technical/sg-sleeping.md) |  |
| [Stunned](../conditions/technical/stunned-status-group.md) | [Stunned](../conditions/stunned.md) | [Freedom of Movement](../spells/level-4/freedom-of-movement.md) [Greater Restoration](../spells/level-5/greater-restoration.md) [(more)](../conditions/technical/stunned-status-group.md) |  |
| [Unconscious](../conditions/technical/unconscious-status-group.md) | *(none)* | [(more)](../conditions/technical/unconscious-status-group.md) | [(more)](../conditions/technical/unconscious-status-group.md) <br> |

1. ↑ Many Condition Types have a specific condition that serves as the most basic form.
2. ↑ 2.0 2.1 Gives [Advantage](advantage.md) on [Saving Throws](saving-throws.md)
3. ↑ Elemental and fey only.

## List of Conditions

The list of all conditions in the game is split into the following pages so as to limit the size of each page:

- [Conditions/List (1-500)](../lists/conditions-list-1-500.md)
- [Conditions/List (501-1000)](../lists/conditions-list-501-1000.md)
- [Conditions/List (1001-1500)](../lists/conditions-list-1001-1500.md)
