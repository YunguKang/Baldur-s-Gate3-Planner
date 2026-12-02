---
id: conditions
title_en: Conditions
title_ko: 상태
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Conditions
source_revision: 447208
source_lastmod: '2026-11-26T21:47:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 상태 (Conditions)

**상태**는 캐릭터의 상황에 생기는 변화로, 이로운 것과 해로운 것이 모두 있다. 특정 [주문](https://bg3.wiki/wiki/Spells), 클래스 특성, 표면 및 기타 환경적 위험 요소 등이 상태를 가할 수 있다. 많은 상태는 일시적이며, 일부는 알맞은 주문이나 물약으로 제거할 수 있다.

## 중첩 ID

모든 상태에는 게임 안에서 보이지 않는 중첩 ID가 있다. 중첩 ID가 같은 두 상태는 동시에 적용될 수 없다. 예를 들어 [신속](https://bg3.wiki/wiki/Hastened_(condition)), [천상의 가속](https://bg3.wiki/wiki/Celestial_Haste_(condition)), [가속 포자](https://bg3.wiki/wiki/Haste_Spores_(condition))는 모두 중첩 ID가 `HASTE`이므로 동시에 가질 수 없다. 같은 상태나 같은 중첩 ID가 다시 적용될 때 일어나는 일은 적용되는 상태들의 [중첩 유형](conditions.md)과 [중첩 우선순위](conditions.md)의 조합으로 정해진다.

## 중첩 유형

중첩 유형은 같은 상태나 중첩 ID가 같은 상태가 이미 있을 때 상태가 적용되면 어떻게 되는지를 정한다. 중첩 ID가 같은 여러 상태가 한 크리처에게 가해질 때 어느 상태가 적용되거나 남는지를 정하고, 어떤 상태가 서로 더해져 지속 시간이 늘어날 수 있는지도 정한다.

중첩 유형은 네 가지다:

- **중첩**: 새 상태가 따로 적용되어, 같은 상태가 여러 개 있을 수 있다.
- **무시**: 새 상태는 적용되지 않고, 기존 상태가 현재 지속 시간을 유지한 채 그대로 남는다. 장비에서 오는 상태에 자주 쓰인다. 예를 들어 캐릭터가 긴 휴식까지 지속되는 [나무껍질 피부](https://bg3.wiki/wiki/Barkskin_(condition))를 가진 채 [나무껍질 갑옷](https://bg3.wiki/wiki/Barkskin_Armour)을 장착해도, 갑옷에서 오는 상태가 긴 휴식까지 지속되는 상태를 대체하지 않는다.
- **덮어쓰기**: 기존 상태가 새 상태로 대체된다. 예를 들어 캐릭터가 [신속의 물약](https://bg3.wiki/wiki/Potion_of_Speed)을 마셔 [신속](https://bg3.wiki/wiki/Hastened_(condition)) 상태인 채 하나를 더 마시면, 현재 가진 상태가 대체되면서 즉시 [무기력](https://bg3.wiki/wiki/Lethargic) 상태가 된다.
- **가산**: 새 상태의 지속 시간이 기존 상태의 지속 시간에 더해진다. 따라서 크리처에게 [광휘 구체](https://bg3.wiki/wiki/Radiating_Orb)가 1턴 남아 있을 때 2턴짜리를 다시 받으면 3턴이 남게 된다.

## 지속 시간

상태의 지속 시간은 그 상태를 가한 출처가 정한다. 일부 상태에는 지속 시간이 없다. 지속 효과 특성이나 무언가의 근처에 서 있는 것처럼 다른 조건에 따라 활성화되는 상태가 그럴 수 있다. [약간 가려짐](https://bg3.wiki/wiki/Lightly_Obscured)은 지속 시간이 없는 상태다. 대신 크리처가 조명이 부족한 곳에서 [숨기](https://bg3.wiki/wiki/Hiding)를 하고 있으면 자동으로 적용되고, 숨기가 끝나면 자동으로 제거된다. 시간이 지나도 지속 시간이 줄지 않는 상태도 있다. 보유자가 맞을 때 지속 시간이 줄어드는 [비전 보호막](https://bg3.wiki/wiki/Arcane_Ward_(condition))처럼 다른 조건의 결과로 지속 시간이 줄어드는 상태가 그럴 수 있다. 캐릭터가 대화나 컷신 중일 때에도 상태의 지속 시간은 줄지 않는다. 다만 이는 대화/컷신에 실제로 참여한 캐릭터에게만 해당하며, 엿듣기만 하는 캐릭터에게는 해당하지 않는다.

### 틱 유형

틱 유형은 상태가 남은 지속 시간을 줄이고 효과를 적용하는 시점을 정한다. 대부분은 영향을 받는 크리처의 턴 시작 또는 종료 시점이다. 파티원이 [턴제 모드](turn-based-mode.md)나 전투 모드 밖에 있을 때 한 턴은 6초다. 틱 유형은 게임 안에 표시되지 않지만, 지속 시간이 짧은 효과에는 특히 중요할 수 있다.

> 같이 보기: [Status properties/TickingWithSource](https://bg3.wiki/wiki/Status_properties/TickingWithSource)

틱 유형은 다음과 같다:

- **StartTurn**: 상태가 크리처의 턴 시작 시 지속 시간을 잃으며, 이것이 기본 동작이다. 이 틱 유형의 상태는 사실상 명시된 지속 시간보다 한 턴 짧게 지속된다. 예를 들어 지속 시간 1턴인 [빙결](https://bg3.wiki/wiki/Frozen) 효과([오한](https://bg3.wiki/wiki/Chilled)에서 발생)는 빙결된 크리처의 턴 시작 시 곧바로 끝나서, 그 크리처를 한 턴도 무력화하지 못한다. 2턴인 [빙결](https://bg3.wiki/wiki/Frozen) 효과([서리로 뒤덮임](https://bg3.wiki/wiki/Encrusted_with_Frost)에서 발생)도 같은 이유로 사실상 1턴만 지속된다.
- **EndTurn**: 상태가 크리처의 턴 종료 시 지속 시간을 잃는다. [칼날 보호](https://bg3.wiki/wiki/Blade_Ward_(condition))가 그 예다. 크리처가 이런 상태를 1턴 동안 자신에게 적용하면 턴을 끝내는 즉시 상태를 잃는다. [행동 연쇄](https://bg3.wiki/wiki/Action_Surge)를 사용하는 경우가 그 예다.
- **StartRound**: 상태가 라운드 *시작* 시 지속 시간을 잃는다. 라운드 시작은 우선권 순서의 첫 번째 크리처가 턴을 시작하기 전이다.
- **EndRound**: 상태가 라운드 *종료* 시 지속 시간을 잃는다. 라운드 종료는 우선권 순서의 마지막 크리처가 턴을 끝낸 뒤다.

## 상태 속성

일부 상태에는 전투를 시작하게 하거나 시간이 지나도 지속 시간이 줄지 않는 등 다르게 작동하게 하는 특수한 속성이 있다.

다음은 모든 상태 속성의 목록이다:

| 이름 | 설명 |
|---|---|
| [None](https://bg3.wiki/wiki/Status_properties/None) |  |
| [공연 중](https://bg3.wiki/wiki/Status_properties/Performing) |  |
| [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat) |  |
| [BringIntoCombat](https://bg3.wiki/wiki/Status_properties/BringIntoCombat) | 이 태그가 붙은 상태가 적용되면 파티가 강제로 전투에 들어간다. |
| [ForceOverhead](https://bg3.wiki/wiki/Status_properties/ForceOverhead) | 상태가 적용되고 제거될 때 크리처의 모델 위에 상태를 표시한다. |
| [IsChanneled](https://bg3.wiki/wiki/Status_properties/IsChanneled) |  |
| [IsInvulnerable](https://bg3.wiki/wiki/Status_properties/IsInvulnerable) | 이 상태의 크리처는 피해를 받지 않는다. |
| [ExcludeFromPortraitRendering](https://bg3.wiki/wiki/Status_properties/ExcludeFromPortraitRendering) |  |
| [LoseControl](https://bg3.wiki/wiki/Status_properties/LoseControl) | 플레이어의 캐릭터 조종을 중단하고 해당 캐릭터의 사용자 인터페이스를 건너뛴다 |
| [ForceNeutralInteractions](https://bg3.wiki/wiki/Status_properties/ForceNeutralInteractions) |  |
| [PeaceOnly](https://bg3.wiki/wiki/Status_properties/PeaceOnly) | 전투 밖에서만 사용할 수 있다. |
| [AllowLeaveCombat](https://bg3.wiki/wiki/Status_properties/AllowLeaveCombat) | 턴제 전투를 강제하지 않는다. 즉 적은 여전히 적대적이지만 파티를 적극적으로 공격하지는 않는다 |
| [DisableImmunityOverhead](https://bg3.wiki/wiki/Status_properties/DisableImmunityOverhead) |  |
| [DisableInteractions](https://bg3.wiki/wiki/Status_properties/DisableInteractions) |  |
| [Toggle](https://bg3.wiki/wiki/Status_properties/Toggle) |  |
| [IgnoreResting](https://bg3.wiki/wiki/Status_properties/IgnoreResting) | 이 상태는 [긴 휴식](resting.md) 후에도 제거되지 않는다. |
| [IgnoredByImmobilized](https://bg3.wiki/wiki/Status_properties/IgnoredByImmobilized) |  |
| [Blind](https://bg3.wiki/wiki/Status_properties/Blind) |  |
| [MultiplyEffectsByDuration](https://bg3.wiki/wiki/Status_properties/MultiplyEffectsByDuration) | 이 상태의 효과는 남은 턴 수만큼 곱해진다. |
| [TickingWithSource](https://bg3.wiki/wiki/Status_properties/TickingWithSource) | 지속 시간이 상태의 출처가 되는 대상의 턴에 줄어든다. |
| [DisableOverhead](https://bg3.wiki/wiki/Status_properties/DisableOverhead) | 상태가 적용되고 제거될 때 크리처의 모델 위에 상태를 표시하지 않는다. |
| [DisableCombatlog](https://bg3.wiki/wiki/Status_properties/DisableCombatlog) | 상태가 적용되거나 제거될 때 전투 기록에 상태를 표시하지 않는다. |
| [DisablePortraitIndicator](https://bg3.wiki/wiki/Status_properties/DisablePortraitIndicator) | 이 상태는 숨겨져 있으며 크리처에게 표시되지 않는다. |
| [ExecuteFunctorsOnOwner](https://bg3.wiki/wiki/Status_properties/ExecuteFunctorsOnOwner) |  |
| [IsInvulnerableVisible](https://bg3.wiki/wiki/Status_properties/IsInvulnerableVisible) |  |
| [ApplyToDead](https://bg3.wiki/wiki/Status_properties/ApplyToDead) | 이 상태는 물체/크리처가 죽어도 *유지되며*, 죽은 동안과 부활한 뒤에도 남는다. |
| [GiveExp](https://bg3.wiki/wiki/Status_properties/GiveExp) | (잠재적) 전투 상황을 해결했을 때 파티에 경험치를 주는 데 쓰이는 플래그 |
| [연소](https://bg3.wiki/wiki/Status_properties/Burning) |  |
| [NonExtendable](https://bg3.wiki/wiki/Status_properties/NonExtendable) |  |
| [FreezeDuration](https://bg3.wiki/wiki/Status_properties/FreezeDuration) | 이 상태는 시간이 지나도 지속 시간이 줄지 않는다. |
| [UnavailableInActiveRoll](https://bg3.wiki/wiki/Status_properties/UnavailableInActiveRoll) |  |
| [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn) | 크리처의 턴 시작 시 크리처의 모델 위에 상태를 표시한다. |
| [UnsheathInstrument](https://bg3.wiki/wiki/Status_properties/UnsheathInstrument) |  |
| [IndicateDarkness](https://bg3.wiki/wiki/Status_properties/IndicateDarkness) |  |
| [LoseControlFriendly](https://bg3.wiki/wiki/Status_properties/LoseControlFriendly) |  |
| [DisableCapabilitiesMessage](https://bg3.wiki/wiki/Status_properties/DisableCapabilitiesMessage) |  |
| [AllowLeaveDisallowJoinCombat](https://bg3.wiki/wiki/Status_properties/AllowLeaveDisallowJoinCombat) |  |

## 상태 유형

일부 상태에는 그 상태를 어떻게 제거하거나 예방할 수 있는지, 또는 다른 행동에 어떻게 반응하는지를 나타내는 "유형"이 있다.

다음은 특정 상태를 제거하거나 예방하는 몇 가지 방법이다. 각 상태 유형의 치료 및 예방 수단 전체 목록은 해당 문서를 참고한다.

| 유형 | 대표 상태[1] | 제거 | 예방 |
|---|---|---|---|
| [실명](https://bg3.wiki/wiki/Blinded_(status_group)) | [실명](https://bg3.wiki/wiki/Blinded) | [치유](https://bg3.wiki/wiki/Heal) [하급 회복](https://bg3.wiki/wiki/Lesser_Restoration) [치료 물약](https://bg3.wiki/wiki/Remedial_Potion) [(더 보기)](https://bg3.wiki/wiki/Blinded_(status_group)) | [샤의 저녁의 창](https://bg3.wiki/wiki/Shar's_Spear_of_Evening) [강철 감시자 투구](https://bg3.wiki/wiki/Steelwatcher_Helmet) [(더 보기)](https://bg3.wiki/wiki/Blinded_(status_group)) |
| [매혹](https://bg3.wiki/wiki/Charmed_(status_group)) | [매혹](https://bg3.wiki/wiki/Charmed) | [선악 퇴치: 환혹술 해제](https://bg3.wiki/wiki/Dispel_Evil_And_Good:_Break_Enchantment) [정신의 고요](https://bg3.wiki/wiki/Stillness_of_Mind) [(더 보기)](https://bg3.wiki/wiki/Charmed_(status_group)) | [현혹 방어](https://bg3.wiki/wiki/Beguiling_Defences) [감정 진정](https://bg3.wiki/wiki/Calm_Emotions) [요정 혈통](https://bg3.wiki/wiki/Fey_Ancestry) [2] [(더 보기)](https://bg3.wiki/wiki/Charmed_(status_group)) |
| [저주](https://bg3.wiki/wiki/Cursed_(status_group)) | *(없음)* | [상급 회복](https://bg3.wiki/wiki/Greater_Restoration) [저주 해제](https://bg3.wiki/wiki/Remove_Curse) [(더 보기)](https://bg3.wiki/wiki/Cursed_(status_group)) | [(더 보기)](https://bg3.wiki/wiki/Cursed_(status_group)) |
| [질병](https://bg3.wiki/wiki/Diseased_(status_group)) | *(없음)* | [치유](https://bg3.wiki/wiki/Heal) [치유의 손길](https://bg3.wiki/wiki/Lay_on_Hands) [하급 회복](https://bg3.wiki/wiki/Lesser_Restoration) [(더 보기)](https://bg3.wiki/wiki/Diseased_(status_group)) | [신성한 건강](https://bg3.wiki/wiki/Divine_Health) [신체의 순수](https://bg3.wiki/wiki/Purity_of_Body) [(더 보기)](https://bg3.wiki/wiki/Diseased_(status_group)) |
| [공포](https://bg3.wiki/wiki/Frightened_(status_group)) | [공포](https://bg3.wiki/wiki/Frightened) | [선악 퇴치](https://bg3.wiki/wiki/Dispel_Evil_And_Good) [정신의 고요](https://bg3.wiki/wiki/Stillness_of_Mind) [(더 보기)](https://bg3.wiki/wiki/Frightened_(status_group)) | [용기의 오라](https://bg3.wiki/wiki/Aura_of_Courage) [감정 진정](https://bg3.wiki/wiki/Calm_Emotions) [영웅심](https://bg3.wiki/wiki/Heroism) [자연의 수호](https://bg3.wiki/wiki/Nature's_Ward) [3] [(더 보기)](https://bg3.wiki/wiki/Frightened_(status_group)) |
| [행동 불능](https://bg3.wiki/wiki/Incapacitated_(status_group)) | [행동 불능](https://bg3.wiki/wiki/Incapacitated_(condition)) | [(더 보기)](https://bg3.wiki/wiki/Incapacitated_(status_group)#Removal) | [(더 보기)](https://bg3.wiki/wiki/Incapacitated_(status_group)#Immunity) |
| [마비](https://bg3.wiki/wiki/Paralyzed_(status_group)) | [마비](https://bg3.wiki/wiki/Paralysed) | [연고의 화살](https://bg3.wiki/wiki/Arrow_of_Salving) [하급 회복](https://bg3.wiki/wiki/Lesser_Restoration) [(더 보기)](https://bg3.wiki/wiki/Paralyzed_(status_group)#Removal) | [교활한 이동의 영약](https://bg3.wiki/wiki/Elixir_of_Guileful_Movement) [자유 행동의 반지](https://bg3.wiki/wiki/Ring_of_Free_Action) [이동의 자유](https://bg3.wiki/wiki/Freedom_of_Movement) [(더 보기)](https://bg3.wiki/wiki/Paralyzed_(status_group)#Immunity) |
| [석화](https://bg3.wiki/wiki/Petrified_(status_group)) | [석화](https://bg3.wiki/wiki/Petrified) | [바실리스크 기름](https://bg3.wiki/wiki/Basilisk_Oil) [상급 회복](https://bg3.wiki/wiki/Greater_Restoration) [(더 보기)](https://bg3.wiki/wiki/Petrified_(status_group)#Removal) |  |
| [중독](https://bg3.wiki/wiki/Poisoned_(status_group)) | [중독](https://bg3.wiki/wiki/Poisoned) | [해독제](https://bg3.wiki/wiki/Antidote) [치유의 손길](https://bg3.wiki/wiki/Lay_on_Hands) [하급 회복](https://bg3.wiki/wiki/Lesser_Restoration) [(더 보기)](https://bg3.wiki/wiki/Poisoned_(status_group)#Removal) | [독 저항의 영약](https://bg3.wiki/wiki/Elixir_of_Poison_Resistance) [독으로부터의 보호](https://bg3.wiki/wiki/Protection_from_Poison)[2] [신체의 순수](https://bg3.wiki/wiki/Purity_of_Body) [(더 보기)](https://bg3.wiki/wiki/Poisoned_(status_group)#Immunity) |
| [변이](https://bg3.wiki/wiki/Polymorphed_(status_group)) | [변이](https://bg3.wiki/wiki/Polymorphed) | [생명력](hit-points.md)을 모두 잃음 [(더 보기)](https://bg3.wiki/wiki/Polymorphed_(status_group)#Removal) | [불변의 형상](https://bg3.wiki/wiki/Immutable_Form) [(더 보기)](https://bg3.wiki/wiki/Polymorphed_(status_group)#Immunity) |
| [넘어짐](https://bg3.wiki/wiki/Prone_(status_group)) | [넘어짐](https://bg3.wiki/wiki/Prone) | [돕기](https://bg3.wiki/wiki/Help) [(더 보기)](https://bg3.wiki/wiki/Prone_(status_group)#Removal) | [(더 보기)](https://bg3.wiki/wiki/Prone_(status_group)#Immunity) |
| [포박](https://bg3.wiki/wiki/Restrained_(status_group)) | [포박](https://bg3.wiki/wiki/Restrained) | [돕기](https://bg3.wiki/wiki/Help) [(더 보기)](https://bg3.wiki/wiki/Restrained_(status_group)#Removal) | [교활한 이동의 영약](https://bg3.wiki/wiki/Elixir_of_Guileful_Movement) [자유 행동의 반지](https://bg3.wiki/wiki/Ring_of_Free_Action) [이동의 자유](https://bg3.wiki/wiki/Freedom_of_Movement) [(더 보기)](https://bg3.wiki/wiki/Restrained_(status_group)#Immunity) |
| [수면](https://bg3.wiki/wiki/SG_Sleeping) | [수면](https://bg3.wiki/wiki/Sleeping) | [밀치기](https://bg3.wiki/wiki/Shove) [넘어짐](https://bg3.wiki/wiki/Prone) [젖음](https://bg3.wiki/wiki/Wet) [(더 보기)](https://bg3.wiki/wiki/SG_Sleeping#Removal) |  |
| [기절](https://bg3.wiki/wiki/Stunned_(status_group)) | [기절](https://bg3.wiki/wiki/Stunned) | [이동의 자유](https://bg3.wiki/wiki/Freedom_of_Movement) [상급 회복](https://bg3.wiki/wiki/Greater_Restoration) [(더 보기)](https://bg3.wiki/wiki/Stunned_(status_group)#Removal) |  |
| [의식 불명](https://bg3.wiki/wiki/Unconscious_(status_group)) | *(없음)* | [(더 보기)](https://bg3.wiki/wiki/Unconscious_(status_group)#Removal) | [(더 보기)](https://bg3.wiki/wiki/Unconscious_(status_group)#Immunity) <br> |

1. ↑ 많은 상태 유형에는 가장 기본적인 형태 역할을 하는 특정 상태가 있다.
2. ↑ 2.0 2.1 [내성 굴림](saving-throws.md)에 [이점](advantage.md)을 부여한다
3. ↑ 원소와 요정만 해당.

## 상태 목록

게임 내 모든 상태의 목록은 각 문서의 크기를 제한하기 위해 다음 문서들로 나뉘어 있다:

- [상태/목록 (1-500)](https://bg3.wiki/wiki/Conditions/List_(1-500))
- [상태/목록 (501-1000)](https://bg3.wiki/wiki/Conditions/List_(501-1000))
- [상태/목록 (1001-1500)](https://bg3.wiki/wiki/Conditions/List_(1001-1500))
