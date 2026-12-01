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

All conditions have a stack ID that is not visible in-game. Two conditions with the same stack ID cannot be applied at the same time. For example, it is not possible to have [Hastened](https://bg3.wiki/wiki/Hastened_(condition)), and [Celestial Haste](https://bg3.wiki/wiki/Celestial_Haste_(condition)) and [Haste Spores](https://bg3.wiki/wiki/Haste_Spores_(condition)) at the same time since they all have the stack ID `HASTE`. What happens the same condition and / or stack ID is applied again is determined by the combination of [stack type](https://bg3.wiki/wiki/Stack_type) and [stack priority](https://bg3.wiki/wiki/Stack_priority) of the conditions which are to be applied.

## Stack type

Stack type determines what happens when a condition is applied when that same condition or a condition with the same stack ID is already present. It resolves which condition applies or remains if multiple conditions of the same stack ID are brought upon a creature, and determines which conditions can be added on top of each other for increased duration.

There are four different stack types:

- **Stack**: The new condition is applied separately, allowing multiple instances of the same condition.
- **Ignore**: The new condition is not applied, and the present stays as it is, keeping its current duration. Often used by equipment variation of conditions, e.g., if a character has [Barkskin](https://bg3.wiki/wiki/Barkskin_(condition)) until long rest and equips the [Barkskin Armour](https://bg3.wiki/wiki/Barkskin_Armour), the condition from the armour does not replace the one they have until long rest.
- **Overwrite**: The present condition is replaced by the new one. For example, if a character has [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) from drinking a [Potion of Speed](https://bg3.wiki/wiki/Potion_of_Speed) and drinks another one, it replaces the condition they currently have, immediately making them [Lethargic](https://bg3.wiki/wiki/Lethargic).
- **Additive**: The duration of the new condition is added onto the duration of the already present condition. So if a creature has 1 turn of [Radiating Orb](https://bg3.wiki/wiki/Radiating_Orb) remaining and receives it again for 2 turns, it then has 3 turns remaining.

## Duration

The duration of a condition is determined by the source the condition is applied from. Some conditions do not have durations. These may be conditions which are active based on something else, like a passive feature or standing near something. The condition [Lightly Obscured](https://bg3.wiki/wiki/Lightly_Obscured) is a condition that does not have a duration. Instead it is automatically applied if a creature is [Hiding](https://bg3.wiki/wiki/Hiding) in a place with scant lighting, and is automatically removed when hiding ends. There are also conditions that do not lose duration over time. These may be conditions that lose duration as a result of something else, like [Arcane Ward](https://bg3.wiki/wiki/Arcane_Ward_(condition)) which loses duration when its bearer is hit. Conditions also do not lose duration if a character is in in dialogue or a cutscene. However, this only counts for characters that are actually part of the dialogue/cutscene, not just listening in.

### Tick type

Tick type determines when a condition reduces its remaining duration and applies its effects. Most of the time this is either at the start or end of an affected creature's turn. When a party member is outside [turn-based mode](turn-based-mode.md) or combat mode, one turn is 6 seconds. Tick type is not displayed in-game, but it can be particularly important for short duration effects.

> See also: [Status properties/TickingWithSource](https://bg3.wiki/wiki/Status_properties/TickingWithSource)

The different tick types are:

- **StartTurn**: The condition loses its duration at the start of the creature's turn, which is the default behaviour. Conditions with this tick type effectively last one turn less than their stated duration. For example, a 1 turn duration [Frozen](https://bg3.wiki/wiki/Frozen) effect (from [Chilled](https://bg3.wiki/wiki/Chilled)) ends immediately at the start of the frozen creature's turn without disabling it for a single turn. A 2 turn [Frozen](https://bg3.wiki/wiki/Frozen) effect (from [Encrusted with Frost](https://bg3.wiki/wiki/Encrusted_with_Frost)) effectively lasts only for 1 turn for the same reason.
- **EndTurn**: The condition loses its duration at the end of the creature's turn. An example of this is [Blade Ward](https://bg3.wiki/wiki/Blade_Ward_(condition)). If a creature applies a condition like this to itself that lasts for 1 turn it loses the condition as soon as it ends its turn, for example using [Action Surge](https://bg3.wiki/wiki/Action_Surge).
- **StartRound**: The condition loses its duration at the *start* of the round. The start of the round happens before the first creature in the initiative order starts its turn.
- **EndRound**: The condition loses its duration at the *end* of the round. The end of the round happens after the last creature in the initiative order ends its turn.

## Status properties

Some conditions have special properties that make them behave in different ways such as initiating combat or not losing duration over time.

Here is a list of all Status properties:

| Name | Description |
|---|---|
| [None](https://bg3.wiki/wiki/Status_properties/None) |  |
| [Performing](https://bg3.wiki/wiki/Status_properties/Performing) |  |
| [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat) |  |
| [BringIntoCombat](https://bg3.wiki/wiki/Status_properties/BringIntoCombat) | Upon applying a condition flagged with this tag: the party is forced into combat. |
| [ForceOverhead](https://bg3.wiki/wiki/Status_properties/ForceOverhead) | Displays the condition over the creature's model when applied and removed. |
| [IsChanneled](https://bg3.wiki/wiki/Status_properties/IsChanneled) |  |
| [IsInvulnerable](https://bg3.wiki/wiki/Status_properties/IsInvulnerable) | Creatures with this condition do not take damage. |
| [ExcludeFromPortraitRendering](https://bg3.wiki/wiki/Status_properties/ExcludeFromPortraitRendering) |  |
| [LoseControl](https://bg3.wiki/wiki/Status_properties/LoseControl) | Suspends player control of the character, skipping their user interface |
| [ForceNeutralInteractions](https://bg3.wiki/wiki/Status_properties/ForceNeutralInteractions) |  |
| [PeaceOnly](https://bg3.wiki/wiki/Status_properties/PeaceOnly) | Can only be used outside combat. |
| [AllowLeaveCombat](https://bg3.wiki/wiki/Status_properties/AllowLeaveCombat) | No forced turn-based combat: meaning enemies are still hostile but not actively attacking the party |
| [DisableImmunityOverhead](https://bg3.wiki/wiki/Status_properties/DisableImmunityOverhead) |  |
| [DisableInteractions](https://bg3.wiki/wiki/Status_properties/DisableInteractions) |  |
| [Toggle](https://bg3.wiki/wiki/Status_properties/Toggle) |  |
| [IgnoreResting](https://bg3.wiki/wiki/Status_properties/IgnoreResting) | This condition is not removed after a [long rest](https://bg3.wiki/wiki/Long_rest). |
| [IgnoredByImmobilized](https://bg3.wiki/wiki/Status_properties/IgnoredByImmobilized) |  |
| [Blind](https://bg3.wiki/wiki/Status_properties/Blind) |  |
| [MultiplyEffectsByDuration](https://bg3.wiki/wiki/Status_properties/MultiplyEffectsByDuration) | The effects of this condition is multiplied by the amount of turns remaining. |
| [TickingWithSource](https://bg3.wiki/wiki/Status_properties/TickingWithSource) | Duration ticks down on the turn of the condition's source. |
| [DisableOverhead](https://bg3.wiki/wiki/Status_properties/DisableOverhead) | Does not show the condition over the creature's model when applied and removed. |
| [DisableCombatlog](https://bg3.wiki/wiki/Status_properties/DisableCombatlog) | Does not show the condition in the combat log when applied or removed. |
| [DisablePortraitIndicator](https://bg3.wiki/wiki/Status_properties/DisablePortraitIndicator) | This condition is hidden and does not shown on the creature. |
| [ExecuteFunctorsOnOwner](https://bg3.wiki/wiki/Status_properties/ExecuteFunctorsOnOwner) |  |
| [IsInvulnerableVisible](https://bg3.wiki/wiki/Status_properties/IsInvulnerableVisible) |  |
| [ApplyToDead](https://bg3.wiki/wiki/Status_properties/ApplyToDead) | This condition *persists* even if the object/creatures dies, and remains both in death and after resurrection. |
| [GiveExp](https://bg3.wiki/wiki/Status_properties/GiveExp) | Flag used to give the party expierence points upon: resolving a (potential) combat situation |
| [Burning](https://bg3.wiki/wiki/Status_properties/Burning) |  |
| [NonExtendable](https://bg3.wiki/wiki/Status_properties/NonExtendable) |  |
| [FreezeDuration](https://bg3.wiki/wiki/Status_properties/FreezeDuration) | This condition does not lose duration over time. |
| [UnavailableInActiveRoll](https://bg3.wiki/wiki/Status_properties/UnavailableInActiveRoll) |  |
| [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn) | Displays the condition over the creatrues model at the start of their turn. |
| [UnsheathInstrument](https://bg3.wiki/wiki/Status_properties/UnsheathInstrument) |  |
| [IndicateDarkness](https://bg3.wiki/wiki/Status_properties/IndicateDarkness) |  |
| [LoseControlFriendly](https://bg3.wiki/wiki/Status_properties/LoseControlFriendly) |  |
| [DisableCapabilitiesMessage](https://bg3.wiki/wiki/Status_properties/DisableCapabilitiesMessage) |  |
| [AllowLeaveDisallowJoinCombat](https://bg3.wiki/wiki/Status_properties/AllowLeaveDisallowJoinCombat) |  |

## Condition types

Some conditions have a "type" which indicates how the condition can be removed, prevented, or how it reacts to other actions.

Here are some ways to remove or prevent certain conditions. For a full list of cures and preventions for each condition type, see their articles.

| Type | Representative[1] | Removal | Prevention |
|---|---|---|---|
| [Blinded](https://bg3.wiki/wiki/Blinded_(status_group)) | [Blinded](../conditions/blinded.md) | [Heal](https://bg3.wiki/wiki/Heal) [Lesser Restoration](https://bg3.wiki/wiki/Lesser_Restoration) [Remedial Potion](https://bg3.wiki/wiki/Remedial_Potion) [(more)](https://bg3.wiki/wiki/Blinded_(Condition_Type)#Removal) | [Shar's Spear of Evening](https://bg3.wiki/wiki/Shar's_Spear_of_Evening) [Steelwatcher Helmet](https://bg3.wiki/wiki/Steelwatcher_Helmet) [(more)](https://bg3.wiki/wiki/Blinded_(Condition_Type)#Immunity) |
| [Charmed](https://bg3.wiki/wiki/Charmed_(status_group)) | [Charmed](https://bg3.wiki/wiki/Charmed) | [Dispel Evil And Good: Break Enchantment](https://bg3.wiki/wiki/Dispel_Evil_And_Good:_Break_Enchantment) [Stillness of Mind](https://bg3.wiki/wiki/Stillness_of_Mind) [(more)](https://bg3.wiki/wiki/Charmed_(Condition_Type)#Removal) | [Beguiling Defences](https://bg3.wiki/wiki/Beguiling_Defences) [Calm Emotions](https://bg3.wiki/wiki/Calm_Emotions) [Fey Ancestry](https://bg3.wiki/wiki/Fey_Ancestry) [2] [(more)](https://bg3.wiki/wiki/Charmed_(Condition_Type)#Immunity) |
| [Cursed](https://bg3.wiki/wiki/Cursed_(status_group)) | *(none)* | [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration) [Remove Curse](https://bg3.wiki/wiki/Remove_Curse) [(more)](https://bg3.wiki/wiki/Cursed_(Condition_Type)#Removal) | [(more)](https://bg3.wiki/wiki/Cursed_(Condition_Type)#Immunity) |
| [Diseased](https://bg3.wiki/wiki/Diseased_(status_group)) | *(none)* | [Heal](https://bg3.wiki/wiki/Heal) [Lay on Hands](https://bg3.wiki/wiki/Lay_on_Hands) [Lesser Restoration](https://bg3.wiki/wiki/Lesser_Restoration) [(more)](https://bg3.wiki/wiki/Diseased_(Condition_Type)#Removal) | [Divine Health](https://bg3.wiki/wiki/Divine_Health) [Purity of Body](https://bg3.wiki/wiki/Purity_of_Body) [(more)](https://bg3.wiki/wiki/Diseased_(Condition_Type)#Immunity) |
| [Frightened](https://bg3.wiki/wiki/Frightened_(status_group)) | [Frightened](../conditions/frightened.md) | [Dispel Evil and Good](https://bg3.wiki/wiki/Dispel_Evil_and_Good) [Stillness of Mind](https://bg3.wiki/wiki/Stillness_of_Mind) [(more)](https://bg3.wiki/wiki/Frightened_(Condition_Type)#Removal) | [Aura of Courage](https://bg3.wiki/wiki/Aura_of_Courage) [Calm Emotions](https://bg3.wiki/wiki/Calm_Emotions) [Heroism](https://bg3.wiki/wiki/Heroism) [Nature's Ward](https://bg3.wiki/wiki/Nature's_Ward) [3] [(more)](https://bg3.wiki/wiki/Frightened_(Condition_Type)#Immunity) |
| [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group)) | [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(condition)) | [(more)](https://bg3.wiki/wiki/Incapacitated_(Condition_Type)#Removal) | [(more)](https://bg3.wiki/wiki/Incapacitated_(Condition_Type)#Immunity) |
| [Paralyzed](https://bg3.wiki/wiki/Paralyzed_(status_group)) | [Paralysed](../conditions/paralysed.md) | [Arrow of Salving](https://bg3.wiki/wiki/Arrow_of_Salving) [Lesser Restoration](https://bg3.wiki/wiki/Lesser_Restoration) [(more)](https://bg3.wiki/wiki/Paralyzed_(Condition_Type)#Removal) | [Elixir of Guileful Movement](https://bg3.wiki/wiki/Elixir_of_Guileful_Movement) [Ring of Free Action](https://bg3.wiki/wiki/Ring_of_Free_Action) [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement) [(more)](https://bg3.wiki/wiki/Paralyzed_(Condition_Type)#Immunity) |
| [Petrified](https://bg3.wiki/wiki/Petrified_(status_group)) | [Petrified](https://bg3.wiki/wiki/Petrified) | [Basilisk Oil](https://bg3.wiki/wiki/Basilisk_Oil) [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration) [(more)](https://bg3.wiki/wiki/Petrified_(Condition_Type)#Removal) |  |
| [Poisoned](https://bg3.wiki/wiki/Poisoned_(status_group)) | [Poisoned](https://bg3.wiki/wiki/Poisoned) | [Antidote](https://bg3.wiki/wiki/Antidote) [Lay on Hands](https://bg3.wiki/wiki/Lay_on_Hands) [Lesser Restoration](https://bg3.wiki/wiki/Lesser_Restoration) [(more)](https://bg3.wiki/wiki/Poisoned_(Condition_Type)#Removal) | [Elixir of Poison Resistance](https://bg3.wiki/wiki/Elixir_of_Poison_Resistance) [Protection from Poison](https://bg3.wiki/wiki/Protection_from_Poison)[2] [Purity of Body](https://bg3.wiki/wiki/Purity_of_Body) [(more)](https://bg3.wiki/wiki/Poisoned_(Condition_Type)#Immunity) |
| [Polymorphed](https://bg3.wiki/wiki/Polymorphed_(status_group)) | [Polymorphed](https://bg3.wiki/wiki/Polymorphed) | Losing all your [hit points](hit-points.md) [(more)](https://bg3.wiki/wiki/Polymorphed_(Condition_Type)#Removal) | [Immutable Form](https://bg3.wiki/wiki/Immutable_Form) [(more)](https://bg3.wiki/wiki/Polymorphed_(Condition_Type)#Immunity) |
| [Prone](https://bg3.wiki/wiki/Prone_(status_group)) | [Prone](../conditions/prone.md) | [Help](../features/actions/help.md) [(more)](https://bg3.wiki/wiki/Prone_(Condition_Type)#Removal) | [(more)](https://bg3.wiki/wiki/Prone_(Condition_Type)#Immunity) |
| [Restrained](https://bg3.wiki/wiki/Restrained_(status_group)) | [Restrained](https://bg3.wiki/wiki/Restrained) | [Help](../features/actions/help.md) [(more)](https://bg3.wiki/wiki/Restrained_(Condition_Type)#Removal) | [Elixir of Guileful Movement](https://bg3.wiki/wiki/Elixir_of_Guileful_Movement) [Ring of Free Action](https://bg3.wiki/wiki/Ring_of_Free_Action) [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement) [(more)](https://bg3.wiki/wiki/Restrained_(Condition_Type)#Immunity) |
| [Sleeping](https://bg3.wiki/wiki/Sleeping_(status_group)) | [Sleeping](../conditions/sleeping.md) | [Shove](../features/actions/shove.md) [Prone](../conditions/prone.md) [Wet](../conditions/wet.md) [(more)](https://bg3.wiki/wiki/Sleeping_(Condition_Type)#Removal) |  |
| [Stunned](https://bg3.wiki/wiki/Stunned_(status_group)) | [Stunned](https://bg3.wiki/wiki/Stunned) | [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement) [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration) [(more)](https://bg3.wiki/wiki/Stunned_(Condition_Type)#Removal) |  |
| [Unconscious](https://bg3.wiki/wiki/Unconscious_(status_group)) | *(none)* | [(more)](https://bg3.wiki/wiki/Unconscious_(Condition_Type)#Removal) | [(more)](https://bg3.wiki/wiki/Unconscious_(Condition_Type)#Immunity) <br> |

1. ↑ Many Condition Types have a specific condition that serves as the most basic form.
2. ↑ 2.0 2.1 Gives [Advantage](advantage.md) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw)
3. ↑ Elemental and fey only.

## List of Conditions

The list of all conditions in the game is split into the following pages so as to limit the size of each page:

- [Conditions/List (1-500)](https://bg3.wiki/wiki/Conditions/List_(1-500))
- [Conditions/List (501-1000)](https://bg3.wiki/wiki/Conditions/List_(501-1000))
- [Conditions/List (1001-1500)](https://bg3.wiki/wiki/Conditions/List_(1001-1500))
