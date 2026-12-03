---
id: spell-flags
title_en: Spell flags
section: spells/technical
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

**Spell flags** are technical properties of abilities. Despite the name, they are not specific to [spells](../spells.md) and are used for all actions in Baldur's Gate 3. Some of these properties are reflected in in-game tooltips such as `IsConcentration`, but others like `HasHighGroundRangeExtension` are hidden, but nevertheless useful to know.

| Spell flag | Meaning |
|---|---|
| `AbortOnSecondarySpellRollFail` | This is used exclusively for actions that can throw another target like [Throw](../../features/actions/throw.md) or [Telekinesis](../level-5/telekinesis.md). It determines if the action continues after failing the `ThrowableSpellRoll` which is usually a [contested](https://bg3.wiki/wiki/Contests) Athletics check. Most throw-like actions have this flag, but some do not such as [Enraged Throw](../../features/actions/enraged-throw.md). Without this flag, creatures cannot avoid being thrown even after winning the contested skill check. |
| `AbortOnSpellRollFail` |  |
| `AddFallDamageOnLand` | For actions that push or move, the target suffers [falling damage](../../core-rules/falling-damage.md) if applicable. |
| `AllowMoveAndCast` | Using this action does not interrupt queued movement. This is only used by [Hide](../../features/actions/hide.md) and related actions and allows players to hide while moving. |
| `CallAlliesSpell` |  |
| `CanAreaDamageEvade` | Actions which deal area damage that can be affected by [Evasion](../../features/passive/evasion.md). |
| `CanDualWield` |  |
| `CannotRotate` |  |
| `CannotTargetCharacter` |  |
| `CannotTargetItems` |  |
| `CannotTargetTerrain` |  |
| `ChasmRecovery` |  |
| `CombatLogSetSingleLineRoll` |  |
| `DisableBlood` | Action does not create a blood splatter when dealing damage. This does not affect the [Blood](../../core-rules/surfaces/blood-surface.md) surface that is spawned, only the particle effects on impact. |
| `DisplayDamageModifiers` |  |
| `DisplayInItemTooltip` | For actions attached to consumable items, show this action in the item tooltip. |
| `DontAbortPerforming` |  |
| `HasHighGroundRangeExtension` | Action receives increased range when targeting enemies at a lower elevation. See [High ground rules](../../core-rules/high-ground-rules.md) for details. |
| `HasSomaticComponent` |  |
| `HasVerbalComponent` | Action requires a verbal component that can be suppressed by [Silenced](../../conditions/silenced.md). |
| `HideInItemTooltip` |  |
| `IgnoreAoO` | For movement actions that do not provoke [attacks of opportunity](../../features/passive/opportunity-attack.md). |
| `IgnorePreviouslyPickedEntities` | For actions that can select multiple targets, this means that a single target cannot be selected multiple times. |
| `IgnoreSilence` |  |
| `IgnoreVisionBlock` | Action can target a creature or point obscured by magical [Darkness](../../core-rules/surfaces/darkness-cloud.md) or a similar effect. |
| `ImmediateCast` | Action is performed immediately when used rather than entering a targeting or confirmation interface. |
| `InventorySelection` | Action opens an inventory selection menu. This is exclusively used for [Throw](../../features/actions/throw.md), [Telekinesis](../level-5/telekinesis.md), and similar actions. |
| `Invisible` | Action can be performed without breaking [Invisibility](../../conditions/invisible.md) or triggering a stealth check with [Greater Invisibility](../../conditions/greater-invisibility-condition.md). See also `Stealth`. |
| `IsAttack` |  |
| `IsConcentration` | Action requires [concentration](../../core-rules/concentration.md). |
| `IsDefaultWeaponAction` |  |
| `IsEnemySpell` |  |
| `IsHarmful` |  |
| `IsJump` |  |
| `IsLinkedSpellContainer` |  |
| `IsMelee` |  |
| `IsSpell` | Action is a proper [spell](../spells.md) and everything that interacts with spells (e.g. [Counterspell](../level-3/counterspell.md)) will apply to this action. |
| `IsSwarmAttack` |  |
| `IsTrap` |  |
| `NoAOEDamageOnLand` |  |
| `NoCameraMove` |  |
| `NoCooldownOnMiss` | This action does not go on cooldown if it misses. |
| `None` |  |
| `PickupEntityAndMove` | This is used exclusively by [Improvised Melee Weapon](../../features/actions/improvised-melee-weapon.md) (and the Berserker variant). It determines if the the target object or creature can be picked up and moved. |
| `RangeIgnoreBlindness` | [Blindness](../../conditions/blinded.md) does not reduce the range of this ability. |
| `RangeIgnoreSourceBounds` |  |
| `RangeIgnoreTargetBounds` |  |
| `RangeIgnoreVerticalThreshold` |  |
| `Stealth` | Action can be performed without breaking [Hiding](../../conditions/hiding.md). See also `Invisible`. |
| `TargetClosestEqualGroundSurface` |  |
| `Temporary` | This action is temporarily granted and appears on the right-hand side of the hotbar in a special section. |
| `UnavailableInDialogs` |  |
| `UNUSED_D` |  |
| `Wildshape` |  |
