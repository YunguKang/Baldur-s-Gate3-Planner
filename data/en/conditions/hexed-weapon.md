---
id: hexed-weapon
title_en: Hexed Weapon
section: conditions
source_url: https://bg3.wiki/wiki/Hexed_Weapon
source_revision: 443689
source_lastmod: '2026-11-28T13:57:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
- Patch 8 content
uids:
- HEXBLADE_BIND
- PACT_BLADE
---

# Hexed Weapon

**Hexed Weapon**

- The warlock bound to this weapon is always [Proficient](https://bg3.wiki/wiki/Proficient) with it.
- The weapon's damage is magical and uses the warlock's [Charisma](https://bg3.wiki/wiki/Charisma) modifier.
- When the warlock attacks with this weapon, there is a chance that [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)) will be applied to the target.

## Technical details

UID

`HEXBLADE_BIND`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `PACT_BLADE`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_RemoveOnRespec](https://bg3.wiki/wiki/SG_RemoveOnRespec)

[More properties](https://bg3.wiki/wiki/Status_properties): [IgnoreResting](https://bg3.wiki/wiki/Status_properties/IgnoreResting)

## Condition: Hexblade's Curse

**[Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition))**

- Cursed by a Hexblade warlock. The warlock who cursed this entity adds their [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) to damage rolls against them. The number they need to [roll](https://bg3.wiki/wiki/Attack_roll) a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) while attacking this entity is also reduced by 1.

## Notes

- The roll to apply Hexblade's Curse is a d20 with no modifiers which must roll at least 17. This means it has a fixed 20% chance to apply and is unaffected by anything that adjusts dice rolls such as [Advantage](https://bg3.wiki/wiki/Advantage).
- The duration for Hexblade's Curse cannot be refreshed by attacking with a Hexed Weapon. It can only be applied to targets that are not currently cursed.

## Sources of Hexed Weapon

- [Pactbound Flail](https://bg3.wiki/wiki/Pactbound_Flail)
- [Pactbound Maul](https://bg3.wiki/wiki/Pactbound_Maul)
- [Pactbound Sickle](https://bg3.wiki/wiki/Pactbound_Sickle)
- [Bind Hexed Weapon](https://bg3.wiki/wiki/Bind_Hexed_Weapon)
- [Pact of the Blade: Flail](https://bg3.wiki/wiki/Pact_of_the_Blade:_Flail)
- [Pact of the Blade: Maul](https://bg3.wiki/wiki/Pact_of_the_Blade:_Maul)
- [Pact of the Blade: Sickle](https://bg3.wiki/wiki/Pact_of_the_Blade:_Sickle)

## Conditions with the same stack ID

Conditions with the

stack ID

PACT_BLADE

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Hexed Weapon | • The warlock bound to this weapon is always [Proficient](https://bg3.wiki/wiki/Proficient) with it.<br>• The weapon's damage is magical and uses the warlock's [Charisma](https://bg3.wiki/wiki/Charisma) modifier.<br>• When the warlock attacks with this weapon, there is a chance that [Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition)) will be applied to the target. |
| [Pact Weapon](https://bg3.wiki/wiki/Pact_Weapon) | • The warlock bound to this weapon is always [Proficient](https://bg3.wiki/wiki/Proficiency) with it. The weapon's damage is magical.<br>• The weapon uses the caster's [Charisma modifier](https://bg3.wiki/wiki/Abilities#Ability_score_modifiers) for [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and damage rolls.<br>• Prevents the weapon from being dropped or otherwise disarmed. |
