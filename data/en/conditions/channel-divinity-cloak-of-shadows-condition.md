---
id: channel-divinity-cloak-of-shadows-condition
title_en: 'Channel Divinity: Cloak of Shadows (condition)'
section: conditions
source_url: https://bg3.wiki/wiki/Channel_Divinity:_Cloak_of_Shadows_(condition)
source_revision: 446346
source_lastmod: '2026-11-28T13:56:14Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- CLOAK_OF_SHADOWS
- INVISIBILITY
---

# Channel Divinity: Cloak of Shadows (condition)

> For the similar effect granted by the [Way of Shadow](../classes/subclasses/way-of-shadow.md) Monk action [Cloak of Shadows](../features/actions/cloak-of-shadows.md), see [Cloak of Shadows](cloak-of-shadows-condition.md).

**Channel Divinity: Cloak of Shadows**

- Has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and imposes [Disadvantage](../core-rules/advantage.md) on enemy Attack Rolls.

Invisibility ends early if the invisible entity attacks, casts another spell, takes an action, or takes damage.

## Technical details

UID

`CLOAK_OF_SHADOWS`

[Stack ID](../core-rules/conditions.md): `INVISIBILITY`

[Status groups](../core-rules/status-groups.md): [SG_Invisible](technical/invisible-status-group.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 2

[More properties](../core-rules/conditions.md): [ExcludeFromPortraitRendering](technical/status-properties-excludefromportraitrendering.md), [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## Notes

- This condition differs from the similarly named [Cloak of Shadows](cloak-of-shadows-condition.md) since it is not lost when entering a [Clear Area](clear-area.md).

## Sources of Channel Divinity: Cloak of Shadows

- [Channel Divinity: Cloak of Shadows](../features/actions/channel-divinity-cloak-of-shadows.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `INVISIBILITY`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Channel Divinity: Cloak of Shadows | • Has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and imposes [Disadvantage](../core-rules/advantage.md) on enemy Attack Rolls. Invisibility ends early if the invisible entity attacks, casts another spell, takes an action, or takes damage. |
| [Cloak of Shadows](cloak-of-shadows-condition.md) | • Has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and imposes [Disadvantage](../core-rules/advantage.md) on enemy Attack Rolls.<br>• Attacking, casting spells, or entering a brightly lit area ends this condition. |
| [Faerie Fire](faerie-fire-condition.md) | • Shedding dim light. Incoming attacks have [Advantage](../core-rules/advantage.md). Cannot be [Invisible](../core-rules/conditions.md). |
| [Gloomweave](gloomweave.md) | • Has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and imposes [Disadvantage](../core-rules/advantage.md) on enemy Attack Rolls. Attacking or casting spells that are not [Shadowslip](../features/actions/shadowslip.md) ends this condition. |
| [Greater Invisibility](greater-invisibility-condition.md) | • Entity has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md). Attack Rolls against it have [Disadvantage](../core-rules/advantage.md)<br>• When interacting with items, casting spells, or attacking, the entity needs to succeed on a [Stealth](../core-rules/skills/stealth.md) [Check](../core-rules/abilities.md) to maintain Invisibility. The Check becomes harder with each successful attempt. |
| [Hide in Plain Sight](hide-in-plain-sight-condition.md) | • Affected entity is invisible. It has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md). It has a +10 bonus to Stealth Checks. Invisibility ends early if the invisible entity moves, attacks, casts another spell, takes an action, or takes damage. |
| [Invisible](invisible.md) | • Has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and imposes [Disadvantage](../core-rules/advantage.md) on enemy Attack Rolls. Invisibility ends early if the invisible entity attacks, casts another spell, interacts with an object, takes an action or bonus action, or is damaged. |
| [Invisible](invisible-misty-escape.md) | • Has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and imposes [Disadvantage](../core-rules/advantage.md) on enemy Attack Rolls.<br>• Invisibility ends early if the invisible entity attacks, casts another spell, takes an action, or takes damage. |
| [One with the Shadows](one-with-the-shadows.md) | • Affected entity is invisible. It has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and imposes [Disadvantage](../core-rules/advantage.md) on enemy Attack Rolls. Invisibility ends early if the invisible entity moves, attacks, casts another spell, takes an action, or takes damage. |
| [Umbral Shroud](umbral-shroud-condition.md) | • Has [Advantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and imposes [Disadvantage](../core-rules/advantage.md) on enemy Attack Rolls. Invisibility ends early if the invisible entity attacks, casts another spell, takes an action, or takes damage. |
