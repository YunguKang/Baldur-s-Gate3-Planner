---
id: dash
title_en: Dash
title_ko: 질주
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Dash
source_revision: 417553
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Common actions
uids:
- Shout_Dash
- Shout_Dash_NPC
- Shout_Dash_HookHorror
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Duration: 1 turn'
---

# 질주 (Dash)

**질주**는 거의 모든 크리처가 쓸 수 있는 기본적인 일반 행동이다. 한 턴 동안 크리처의 이동 속도를 두 배로 늘린다.

## 설명

이번 턴에 더 먼 거리를 이동합니다. [이동 속도](../../core-rules/resources.md)가 두 배가 됩니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 자신
  - 지속 시간: 1턴

## 기술 정보

UIDs

`Shout_Dash`

`Shout_Dash_NPC`

`Shout_Dash_HookHorror`

주문 플래그

[IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [투명](../../spells/technical/invisible-spell-flag.md), NoCameraMove, [은신](../../spells/technical/stealth-spell-flag.md)

## 상태: 질주

**[질주](../../conditions/dash-condition.md)**

지속 시간: 1턴

- [이동 속도](../../core-rules/resources.md)가 두 배가 된다.

## 세부 정보

### 질주 중첩

[행동 연쇄](action-surge.md)나 [가속](../../spells/level-3/haste.md) 같은 특성으로 얻은 추가 행동을 쓰거나, [교활한 행동: 질주](cunning-action-dash.md) 같은 추가 행동 질주를 쓰면 한 턴에 여러 번 질주할 수 있다. 여러 번 질주하면 [질주](../../conditions/dash-condition.md)의 이동 보너스는 곱셈이 아니라 *덧셈*으로 중첩된다. 예를 들어 이동 속도가 9 m (30 ft)인 캐릭터가 두 번 질주하면, 이동 속도가 두 번 두 배가 되는 것(4배)이 아니라 9 m (30 ft)의 보너스 이동 속도가 두 번 더해져 총 27 m (90 ft)(3배)가 된다. 마찬가지로 세 번 질주하면 이동 속도 배율은 8배가 아니라 4배가 된다.

한 턴에 세 번을 넘겨 질주해도 효과가 없다. 이후의 질주는 이동 속도를 더 늘려 주지 않는다.[1]

질주와 비슷한 특수 행동인 [뒤꿈치 부딪치기](click-heels.md)는 일반 질주와 곱셈으로 중첩*된다*. 즉 질주한 뒤 뒤꿈치 부딪치기를 쓰면 이동 속도가 두 배가 되고, 다시 두 배가 되어 4배가 된다. 세 번 질주하고 뒤꿈치 부딪치기를 쓰면 이동 속도가 8배로 늘어난다. 질주와 뒤꿈치 부딪치기의 순서는 상관없으며 이동 속도 증가량의 합계는 같다.

## 질주의 변형

모든 크리처가 쓸 수 있는 기본 질주 행동 외에, 특정 클래스나 특정 조건에서 쓸 수 있는 비용이 더 싼 특수 질주 행동이 여럿 있다.

- [뒤꿈치 부딪치기](click-heels.md) – [신속의 장화](../../equipment/footwear/boots-of-speed.md)가 부여하는, 질주와 비슷한 추가 행동.
- [교활한 행동: 질주](cunning-action-dash.md) – [로그](../../classes/rogue.md)가 2레벨에 쓸 수 있는 추가 행동 질주.
- [질주 (추가 행동)](dash-bonus-action.md) – [신속한 후퇴](../../spells/level-1/expeditious-retreat.md)나 [격노: 독수리의 심장](rage-eagle-heart.md)으로 얻는 추가 행동 질주. 신속한 후퇴를 처음 시전할 때 [질주](../../conditions/dash-condition.md)를 부여받기는 하지만, 일부 상호작용에서는 질주 행동으로 치지 않는다는 점에 유의.
- [바람의 걸음: 질주](step-of-the-wind-dash.md) – [몽크](../../classes/monk.md)가 2레벨에 쓸 수 있는 추가 행동 질주. 이 행동에는 [기 점수](../other/ki-point.md)도 필요하다.

## 관련 아이템

다음 아이템은 질주를 사용할 때 효과를 발동한다.

- [비전 강화의 장화](../../equipment/footwear/boots-of-arcane-bolstering.md) – [비전 충전](../../conditions/arcane-charge.md)을 2턴 부여한다
- [날랜 손가락](../../equipment/handwear/fleetfingers.md) – 비용이 없는 특수 [도약](jump-running.md) 행동을 부여한다
- [전열 돌파자의 장화](../../equipment/footwear/linebreaker-boots.md) – [분노](../../conditions/wrath.md)를 3중첩 부여한다
- [도약의 장화](../../equipment/footwear/springstep-boots.md) – [탄력](../../conditions/momentum.md)을 3중첩 부여한다
- [날랜 가벼운 발](../../equipment/footwear/the-speedy-lightfeet.md) – [번개 충전](../../conditions/lightning-charges.md)을 3 부여한다

이 아이템들은 질주의 변형을 사용할 때도 발동한다. [돌격자](../passive/charger.md)나 [원초의 쇄도](primal-stampede.md) 같은 다른 이동 행동은 이 아이템들에 대해 질주로 치지 않는다.

## 관련 특성

- [야수의 형상: 종마](../passive/aspect-of-the-beast-stallion.md) – [질주](../../conditions/dash-condition.md) 상태가 되면 임시 생명력을 받는다. 야수의 형상 (종마)는 별개의 상태([뒤꿈치 부딪치기](../../conditions/click-heels-condition.md))를 부여하는 뒤꿈치 부딪치기와는 작동하지 않으며, 중첩된 질주도 이름만 같은 별개의 상태이므로 작동하지 않는다는 점에 유의.[1]
- [기동성 사격](mobile-shot.md) – 이 공격을 쓰려면 질주 상태(또는 [퇴각](../../conditions/disengage-condition.md) 상태)가 필요하다. 또한 질주를 한 번 했을 때만 작동하고 중첩된 질주에서는 작동하지 않는다.

## 참고

- [이동 속도 출처 목록](../../lists/list-of-sources-of-movement-speed.md)

## 각주

1. ↑ 1.0 1.1 질주의 코드 구조상, 이후의 질주는 일반 `DASH` 상태를 두 번째 질주 뒤에는 `DASH_STACKED`로, 세 번째 질주 뒤에는 `DASH_STACKED_2`로 교체한다. 세 번째를 넘는 질주 중첩은 지원하지 않으므로 추가 질주는 효과가 없다.
