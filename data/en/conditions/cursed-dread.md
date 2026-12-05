---
id: cursed-dread
title_en: 'Cursed: Dread'
section: conditions
source_url: https://bg3.wiki/wiki/Cursed:_Dread
source_revision: 446430
source_lastmod: '2026-11-28T13:54:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Bugs
- Conditions with shared stack IDs
- Conditions
- Wisdom saving throws
uids:
- CURSE_SKIP_TURN
- BESTOW_CURSE
---

# Cursed: Dread

**Cursed: Dread**

- Each turn, the affected entity has to succeed on a [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md) or skip its turn.

[Cursed](technical/cursed-status-group.md)

## Technical details

UID

`CURSE_SKIP_TURN`

[Stack ID](../core-rules/conditions.md): `BESTOW_CURSE`

[Status groups](../core-rules/status-groups.md): [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[Loses duration](../core-rules/conditions.md): start of turn

## Condition: Cursed: Filled with Dread

**[Cursed: Filled with Dread](cursed-filled-with-dread.md)**

Duration: 1 turn

[WIS](../core-rules/abilities/wisdom.md) [Save](../core-rules/saving-throws.md) ([Spell save DC](../core-rules/dice-rolls.md))

- Gave in to the dread bestowed upon it by its curse, and can't move or take actions, bonus actions, or reactions.

## Bugs

- Due to a coding error, a creature failing the save does not skip its turn if it skipped its previous turn.

## Sources of Cursed: Dread

- [Bestow Curse: Dread](../spells/level-3/bestow-curse-dread.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BESTOW_CURSE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Cursed: Additional Damage](cursed-additional-damage.md) | • Receives an additional 1d8 [Necrotic](../core-rules/damage-types/necrotic.md) damage from the spellcaster's attacks or spells. |
| [Cursed: Attack Disadvantage](cursed-attack-disadvantage.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) against the source of the curse. |
| [Cursed: Charisma](cursed-charisma.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using [Charisma](../core-rules/abilities/charisma.md). |
| [Cursed: Constitution](cursed-constitution.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using [Constitution](../core-rules/abilities/constitution.md). |
| [Cursed: Dexterity](cursed-dexterity.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using [Dexterity](../core-rules/abilities/dexterity.md). |
| Cursed: Dread | • Each turn, the affected entity has to succeed on a [Wisdom](../core-rules/abilities/wisdom.md) [Saving Throw](../core-rules/saving-throws.md) or skip its turn. |
| [Cursed: Intelligence](cursed-intelligence.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using [Intelligence](../core-rules/abilities/intelligence.md). |
| [Cursed: Strength](cursed-strength.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using [Strength](../core-rules/abilities/strength.md). |
| [Cursed: Wisdom](cursed-wisdom.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using [Wisdom](../core-rules/abilities/wisdom.md). |
