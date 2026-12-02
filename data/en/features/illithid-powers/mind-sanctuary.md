---
id: mind-sanctuary
title_en: Mind Sanctuary
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Mind_Sanctuary
source_revision: 404715
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Illithid Powers
uids:
- Target_TAD_MindSanctuary
- Target_MF_MindSanctuary
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Mind Sanctuary'
  - 'Recharge: Long rest'
---

# Mind Sanctuary

**Mind Sanctuary** is an action and [illithid power](https://bg3.wiki/wiki/Illithid_powers). This ability creates a magical nexus that allows those within to take actions and bonus actions interchangeably.

## Description

Sculpt a magical nexus that allows those within to take actions and [bonus actions](https://bg3.wiki/wiki/Bonus_Action) interchangeably.

**(Honour Mode only)** Instead of allowing bonus actions and actions to be used interchangeably, Mind Sanctuary just grants [Mind Sanctuary: Haste](https://bg3.wiki/wiki/Mind_Sanctuary:_Haste). The Mind Sanctuary removes and prevents other sources of [Slowed](https://bg3.wiki/wiki/Slowed) or [Hastened](https://bg3.wiki/wiki/Hastened_(condition)) conditions affecting creatures within it.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Mind Sanctuary
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## Technical details

UIDs

`Target_TAD_MindSanctuary`

Partial illithid version with a once-per-rest cooldown

`Target_MF_MindSanctuary`

Full illithid version without a cooldown

Spell flags

DisableBlood, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Area: Mind Sanctuary

**[Mind Sanctuary](https://bg3.wiki/wiki/Mind_Sanctuary_(area))**Duration: 3 turnsAoE: 3 m (10 ft) Radius Anyone within the Mind Sanctuary can take actions and bonus actions interchangeably. Type: [Summoned](https://bg3.wiki/wiki/Area#Summoned) Condition: Within the Mind Sanctuary **[Within the Mind Sanctuary](https://bg3.wiki/wiki/Within_the_Mind_Sanctuary)** • Affected entity can take actions and bonus actions interchangeably, as long as it stays within the mind sanctuary.<br>• After using both action and bonus action, this condition ends and the affected entity gains the [Mind Sanctuary: Depleted](https://bg3.wiki/wiki/Mind_Sanctuary:_Depleted) condition.

## How to learn

Used by creatures: [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid) and [Partial-illithid](https://bg3.wiki/wiki/Partial-illithid)

Other ways to learn:

- After becoming a [Partial-Illithid](https://bg3.wiki/wiki/Partial-Illithid), unlock from the [illithid power](https://bg3.wiki/wiki/Illithid_powers) skill tree with a [Mind Flayer Parasite Specimen](https://bg3.wiki/wiki/Mind_Flayer_Parasite_Specimen) after obtaining one of the following:
  - [Psionic Backlash](https://bg3.wiki/wiki/Psionic_Backlash)
  - [Freecast](https://bg3.wiki/wiki/Freecast)

## Notes

- The [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid) version does not have a cooldown and can be used at-will.
- If an already hastened creature enters the Honour Mode version, they immediately become [Lethargic](https://bg3.wiki/wiki/Lethargic), as the mind sanctuary overrides and thereby ends their existing haste.

## Bugs

- Using [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack), [Shield Blow](https://bg3.wiki/wiki/Shield_Blow), or [War Caster: Opportunity Spell](https://bg3.wiki/wiki/War_Caster:_Opportunity_Spell) while under the effects of Mind Sanctuary on any difficulty other than Honour Mode takes away an action from the character's current turn if used during their turn or their next turn if it isn't their turn.
- Ending the character's turn with an action while the animation is still ongoing may take an action away from their next turn. Despite this, doing the timing correctly causes the character to not consume class resources.
