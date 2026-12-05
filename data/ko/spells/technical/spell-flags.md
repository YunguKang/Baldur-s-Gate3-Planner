---
id: spell-flags
title_en: Spell flags
title_ko: 주문 플래그
translation: {status: draft, translator: fable, glossary: 0.5-draft}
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

# 주문 플래그 (Spell flags)

**주문 플래그**는 능력의 기술적 속성이다. 이름과 달리 [주문](../spells.md)에만 해당하는 것이 아니라 발더스 게이트 3의 모든 행동에 쓰인다. 이 속성 중 `IsConcentration`처럼 게임 내 툴팁에 반영되는 것도 있고, `HasHighGroundRangeExtension`처럼 숨겨져 있지만 알아 두면 유용한 것도 있다.

| 주문 플래그 | 의미 |
|---|---|
| `AbortOnSecondarySpellRollFail` | [던지기](../../features/actions/throw.md)나 [염동력](../level-5/telekinesis.md)처럼 다른 대상을 던질 수 있는 행동에만 쓰인다. `ThrowableSpellRoll`(보통 [대결](https://bg3.wiki/wiki/Contests) 운동 판정)에 실패한 뒤에도 행동이 계속되는지를 결정한다. 던지기류 행동은 대부분 이 플래그가 있지만, [격분 던지기](../../features/actions/enraged-throw.md)처럼 없는 것도 있다. 이 플래그가 없으면 크리처는 대결 기술 판정에서 이겨도 던져지는 것을 피할 수 없다. |
| `AbortOnSpellRollFail` |  |
| `AddFallDamageOnLand` | 밀치거나 이동시키는 행동에서, 해당되는 경우 대상이 [낙하 피해](../../core-rules/falling-damage.md)를 받는다. |
| `AllowMoveAndCast` | 이 행동을 사용해도 예약된 이동이 중단되지 않는다. [숨기](../../features/actions/hide.md)와 관련 행동에만 쓰이며, 플레이어가 이동하면서 숨을 수 있게 한다. |
| `CallAlliesSpell` |  |
| `CanAreaDamageEvade` | [회피 기동](../../features/passive/evasion.md)의 영향을 받을 수 있는 범위 피해를 주는 행동. |
| `CanDualWield` |  |
| `CannotRotate` |  |
| `CannotTargetCharacter` |  |
| `CannotTargetItems` |  |
| `CannotTargetTerrain` |  |
| `ChasmRecovery` |  |
| `CombatLogSetSingleLineRoll` |  |
| `DisableBlood` | 피해를 줄 때 행동이 피 튀김을 만들지 않는다. 생성되는 [피](../../core-rules/surfaces/blood-surface.md) 지면 효과에는 영향이 없고, 명중 시의 입자 효과에만 영향을 준다. |
| `DisplayDamageModifiers` |  |
| `DisplayInItemTooltip` | 소모성 아이템에 딸린 행동에서, 이 행동을 아이템 툴팁에 표시한다. |
| `DontAbortPerforming` |  |
| `HasHighGroundRangeExtension` | 더 낮은 곳에 있는 적을 대상으로 할 때 행동의 사거리가 늘어난다. 자세한 내용은 [고지대 규칙](../../core-rules/high-ground-rules.md)을 참고한다. |
| `HasSomaticComponent` |  |
| `HasVerbalComponent` | 행동에 음성 구성요소가 필요하며, [침묵](../../conditions/silenced.md)으로 억제될 수 있다. |
| `HideInItemTooltip` |  |
| `IgnoreAoO` | [기회 공격](../../features/passive/opportunity-attack.md)을 유발하지 않는 이동 행동에 쓰인다. |
| `IgnorePreviouslyPickedEntities` | 여러 대상을 선택할 수 있는 행동에서, 한 대상을 여러 번 선택할 수 없음을 뜻한다. |
| `IgnoreSilence` |  |
| `IgnoreVisionBlock` | 마법 [어둠](../../core-rules/surfaces/darkness-cloud.md)이나 비슷한 효과로 가려진 크리처나 지점을 대상으로 삼을 수 있다. |
| `ImmediateCast` | 행동이 대상 지정이나 확인 인터페이스로 들어가지 않고 사용 즉시 수행된다. |
| `InventorySelection` | 행동이 소지품 선택 메뉴를 연다. [던지기](../../features/actions/throw.md), [염동력](../level-5/telekinesis.md) 및 비슷한 행동에만 쓰인다. |
| `Invisible` | [투명](../../conditions/invisible.md)을 깨지 않고, 또는 [상급 투명](../../conditions/greater-invisibility-condition.md) 상태에서 은신 판정을 유발하지 않고 행동을 수행할 수 있다. `Stealth`도 참고. |
| `IsAttack` |  |
| `IsConcentration` | 행동에 [집중](../../core-rules/concentration.md)이 필요하다. |
| `IsDefaultWeaponAction` |  |
| `IsEnemySpell` |  |
| `IsHarmful` |  |
| `IsJump` |  |
| `IsLinkedSpellContainer` |  |
| `IsMelee` |  |
| `IsSpell` | 행동이 정식 [주문](../spells.md)이며, 주문과 상호작용하는 모든 것(예: [주문 반격](../level-3/counterspell.md))이 이 행동에 적용된다. |
| `IsSwarmAttack` |  |
| `IsTrap` |  |
| `NoAOEDamageOnLand` |  |
| `NoCameraMove` |  |
| `NoCooldownOnMiss` | 이 행동은 빗나가면 재사용 대기 상태가 되지 않는다. |
| `None` |  |
| `PickupEntityAndMove` | [임기응변 근접 무기](../../features/actions/improvised-melee-weapon.md)(및 광전사 변형)에만 쓰인다. 대상 물체나 크리처를 집어 들고 옮길 수 있는지를 결정한다. |
| `RangeIgnoreBlindness` | [실명](../../conditions/blinded.md)이 이 능력의 사거리를 줄이지 않는다. |
| `RangeIgnoreSourceBounds` |  |
| `RangeIgnoreTargetBounds` |  |
| `RangeIgnoreVerticalThreshold` |  |
| `Stealth` | [숨기](../../conditions/hiding.md)를 깨지 않고 행동을 수행할 수 있다. `Invisible`도 참고. |
| `TargetClosestEqualGroundSurface` |  |
| `Temporary` | 이 행동은 일시적으로 부여되며 단축바 오른쪽의 특별 구역에 나타난다. |
| `UnavailableInDialogs` |  |
| `UNUSED_D` |  |
| `Wildshape` |  |
