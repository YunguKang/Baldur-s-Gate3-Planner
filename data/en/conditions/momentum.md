---
id: momentum
title_en: Momentum
section: conditions
source_url: https://bg3.wiki/wiki/Momentum
source_revision: 447078
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack priority (temp)
- Has tick type
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- MAG_MOMENTUM
- MAG_MOMENTUM
---

# Momentum

**Momentum**

- Spurred on by a sense of urgency. [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) increased by 1.5 m (5 ft) per remaining duration of this effect.
- Removed when [Restrained](https://bg3.wiki/wiki/Restrained), [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group)), [Prone](https://bg3.wiki/wiki/Prone_(status_group)), or slowed down.
- **Momentum** has a maximum Duration: 5 turns.

## Technical details

UID

`MAG_MOMENTUM`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `MAG_MOMENTUM`

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): add to duration

[More properties](https://bg3.wiki/wiki/Status_properties): [MultiplyEffectsByDuration](https://bg3.wiki/wiki/Status_properties/MultiplyEffectsByDuration)

## Notes

- The [Early Access](https://bg3.wiki/wiki/Early_Access) item [Chain of Liberation](https://bg3.wiki/wiki/Chain_of_Liberation) interacted with Momentum: once per turn, the wearer could reduce the duration of their Momentum by 1 turn to Sprint, rushing forward in a straight 6 m (20 ft). line that did not provoke [Opportunity Attacks](https://bg3.wiki/wiki/Opportunity_Attacks).

## Bugs

- Due to miscoded `StatusHasStatusGroup()` checks, no conditions besides [Slowed](https://bg3.wiki/wiki/Slowed) prematurely removes Momentum.

## Sources of Momentum

- [Boots of Elemental Momentum](https://bg3.wiki/wiki/Boots_of_Elemental_Momentum)
- [Boots of Striding](https://bg3.wiki/wiki/Boots_of_Striding)
- [Gibus of the Worshipful Servant](https://bg3.wiki/wiki/Gibus_of_the_Worshipful_Servant)
- [Haste Helm](https://bg3.wiki/wiki/Haste_Helm)
- [Speedy Reply](https://bg3.wiki/wiki/Speedy_Reply)
- [Springstep Boots](https://bg3.wiki/wiki/Springstep_Boots)
- [Spurred Band](https://bg3.wiki/wiki/Spurred_Band)
- [Elemental Momentum](https://bg3.wiki/wiki/Elemental_Momentum)
- [Focused Stride](https://bg3.wiki/wiki/Focused_Stride)
- [Frantic Urgency](https://bg3.wiki/wiki/Frantic_Urgency)
- [Lickspittle's Alertness](https://bg3.wiki/wiki/Lickspittle%27s_Alertness)
- [Nimble Attack](https://bg3.wiki/wiki/Nimble_Attack)
- [Smooth Start](https://bg3.wiki/wiki/Smooth_Start)
- [Swift Strides](https://bg3.wiki/wiki/Swift_Strides)
