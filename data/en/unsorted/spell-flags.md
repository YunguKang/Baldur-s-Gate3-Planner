---
id: spell-flags
title_en: Spell flags
section: unsorted
source_url: https://bg3.wiki/wiki/Spell_flags
source_revision: 449060
source_lastmod: '2026-11-26T21:30:44Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
- Modding resources
---

# Spell flags

**Spell flags** are technical properties of abilities. Despite the name, they are not specific to [spells](https://bg3.wiki/wiki/Spells) and are used for all actions in Baldur's Gate 3. Some of these properties are reflected in in-game tooltips such as `IsConcentration`, but others like `HasHighGroundRangeExtension` are hidden, but nevertheless useful to know.

| Spell flag | Meaning |
|---|---|
| `AbortOnSecondarySpellRollFail` | This is used exclusively for actions that can throw another target like [Throw](https://bg3.wiki/wiki/Throw) or [Telekinesis](https://bg3.wiki/wiki/Telekinesis). It determines if the action continues after failing the `ThrowableSpellRoll` which is usually a [contested](https://bg3.wiki/wiki/Contests) Athletics check. Most throw-like actions have this flag, but some do not such as [Enraged Throw](https://bg3.wiki/wiki/Enraged_Throw). Without this flag, creatures cannot avoid being thrown even after winning the contested skill check. |
| `AbortOnSpellRollFail` |  |
| `AddFallDamageOnLand` | For actions that push or move, the target suffers [falling damage](https://bg3.wiki/wiki/Falling_damage) if applicable. |
| `AllowMoveAndCast` | Using this action does not interrupt queued movement. This is only used by [Hide](https://bg3.wiki/wiki/Hide) and related actions and allows players to hide while moving. |
| `CallAlliesSpell` |  |
| `CanAreaDamageEvade` | Actions which deal area damage that can be affected by [Evasion](https://bg3.wiki/wiki/Evasion). |
| `CanDualWield` |  |
| `CannotRotate` |  |
| `CannotTargetCharacter` |  |
| `CannotTargetItems` |  |
| `CannotTargetTerrain` |  |
| `ChasmRecovery` |  |
| `CombatLogSetSingleLineRoll` |  |
| `DisableBlood` | Action does not create a blood splatter when dealing damage. This does not affect the [Blood](https://bg3.wiki/wiki/Blood_(surface)) surface that is spawned, only the particle effects on impact. |
| `DisplayDamageModifiers` |  |
| `DisplayInItemTooltip` | For actions attached to consumable items, show this action in the item tooltip. |
| `DontAbortPerforming` |  |
| `HasHighGroundRangeExtension` | Action receives increased range when targeting enemies at a lower elevation. See [High ground rules](https://bg3.wiki/wiki/High_ground_rules) for details. |
| `HasSomaticComponent` |  |
| `HasVerbalComponent` | Action requires a verbal component that can be suppressed by [Silenced](https://bg3.wiki/wiki/Silenced). |
| `HideInItemTooltip` |  |
| `IgnoreAoO` | For movement actions that do not provoke [attacks of opportunity](https://bg3.wiki/wiki/Opportunity_Attack). |
| `IgnorePreviouslyPickedEntities` | For actions that can select multiple targets, this means that a single target cannot be selected multiple times. |
| `IgnoreSilence` |  |
| `IgnoreVisionBlock` | Action can target a creature or point obscured by magical [Darkness](https://bg3.wiki/wiki/Darkness_(cloud)) or a similar effect. |
| `ImmediateCast` | Action is performed immediately when used rather than entering a targeting or confirmation interface. |
| `InventorySelection` | Action opens an inventory selection menu. This is exclusively used for [Throw](https://bg3.wiki/wiki/Throw), [Telekinesis](https://bg3.wiki/wiki/Telekinesis), and similar actions. |
| `Invisible` | Action can be performed without breaking [Invisibility](https://bg3.wiki/wiki/Invisible) or triggering a stealth check with [Greater Invisibility](https://bg3.wiki/wiki/Greater_Invisibility_(condition)). See also `Stealth`. |
| `IsAttack` |  |
| `IsConcentration` | Action requires [concentration](https://bg3.wiki/wiki/Concentration). |
| `IsDefaultWeaponAction` |  |
| `IsEnemySpell` |  |
| `IsHarmful` |  |
| `IsJump` |  |
| `IsLinkedSpellContainer` |  |
| `IsMelee` |  |
| `IsSpell` | Action is a proper [spell](https://bg3.wiki/wiki/Spell) and everything that interacts with spells (e.g. [Counterspell](https://bg3.wiki/wiki/Counterspell)) will apply to this action. |
| `IsSwarmAttack` |  |
| `IsTrap` |  |
| `NoAOEDamageOnLand` |  |
| `NoCameraMove` |  |
| `NoCooldownOnMiss` | This action does not go on cooldown if it misses. |
| `None` |  |
| `PickupEntityAndMove` | This is used exclusively by [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon) (and the Berserker variant). It determines if the the target object or creature can be picked up and moved. |
| `RangeIgnoreBlindness` | [Blindness](https://bg3.wiki/wiki/Blinded) does not reduce the range of this ability. |
| `RangeIgnoreSourceBounds` |  |
| `RangeIgnoreTargetBounds` |  |
| `RangeIgnoreVerticalThreshold` |  |
| `Stealth` | Action can be performed without breaking [Hiding](https://bg3.wiki/wiki/Hiding). See also `Invisible`. |
| `TargetClosestEqualGroundSurface` |  |
| `Temporary` | This action is temporarily granted and appears on the right-hand side of the hotbar in a special section. |
| `UnavailableInDialogs` |  |
| `UNUSED_D` |  |
| `Wildshape` |  |
