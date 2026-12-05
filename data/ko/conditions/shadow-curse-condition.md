---
id: shadow-curse-condition
title_en: Shadow Curse (condition)
title_ko: 그림자 저주 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Shadow_Curse_(condition)
source_revision: 447809
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Conditions without sources
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SCL_SHADOW_CURSE
- SCL_SHADOW_CURSE_1
- SCL_SHADOW_CURSE_2
- SCL_SHADOW_CURSE_3
- SCL_SAFE
---

# 그림자 저주 (상태) (Shadow Curse (condition))

> 참고: [그림자 저주](../lore/shadow-curse.md)

**그림자 저주**

- 광원이 없으면 매 턴 2d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다. 이 피해는 파티원이 그림자 저주의 영향을 받는 턴마다 **두 배**가 된다.

## 기술 정보

UID

`SCL_SHADOW_CURSE`

`SCL_SHADOW_CURSE_1`

`SCL_SHADOW_CURSE_2`

`SCL_SHADOW_CURSE_3`

[중첩 ID](../core-rules/conditions.md): `SCL_SAFE`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 상태: 그림자 유입

**[그림자 유입](umbral-influx.md)**

지속 시간: 1 턴

- 그림자의 덩굴이 시체를 휘감아, 어디까지가 몸이고 어디부터가 그림자인지 분간할 수 없게 된다.

## 비고

- 파티원 중 한 명이 그림자 저주의 영향을 받으면 게임이 자동으로 턴제 모드에 들어간다.
- 그림자 저주의 피해는 턴마다 16d4 (16~64) [사령](../core-rules/damage-types/necrotic.md)까지만 증가한다.
- 아직 언데드가 아닌 NPC와 적은 죽을 때 [그림자 유입](umbral-influx.md) 상태를 받으며, 그림자 저주에 대한 보호 없이 죽었다면 HP 절반과 [그림자 저주에 걸린 언데드](shadow-cursed-undead-condition.md) 상태로 되살아난다.
- 그림자 저주를 피하는 효과적인 수단은 다음과 같다:
  - 불붙은 [횃불](../equipment/weapons/torch.md), 근처의 화로, 그 밖의 주변 환경 광원
  - [빛](../spells/level-0/light.md), [춤추는 빛](../spells/level-0/dancing-lights.md), [불꽃 생성](../spells/level-0/produce-flame.md), [태양광](../spells/level-3/daylight.md)처럼 빛을 내는 주문
  - [라센더의 피](../equipment/weapons/the-blood-of-lathander.md)처럼 자연히 빛을 내는 마법 장비
  - [셀루네의 축복](blessing-of-selune.md)
  - [픽시의 축복](pixie-blessing.md)
  - 활성 무기 세트에 들고 있거나 근처 바닥에 놓아둔 [달 등불](../equipment/weapons/moonlantern.md) 또는 [그림자 등불](../equipment/weapons/shadow-lantern.md).
  - [저주 해제](../spells/level-3/remove-curse.md)를 사용해 상태를 제거하는 것. 그러나 영향권을 벗어났다가 다시 들어가면 상태가 다시 적용된다.[1]
- [레이스윈 마을](../locations/reithwin-town.md) 순간이동 지점 주변처럼 그림자 저주가 더 짙은 곳에서는 약한 광원이 즉시 꺼질 수 있다. 이런 구역에서는 *오직* [픽시의 축복](pixie-blessing.md), 달 등불, 그림자 등불만이 그림자 저주가 파티에 영향을 주는 것을 막는다.
- 죽지 않고 두 라운드 연속으로 그림자 저주를 견디면 [이방인](../backgrounds/outlander.md) 출신 캐릭터에게 [고양감](../core-rules/inspiration.md)이 주어진다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SCL_SAFE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [달 방패](moonshield.md) | • [달 등불](../equipment/weapons/moonlantern.md) 또는 [그림자 등불](../equipment/weapons/shadow-lantern.md)의 빛으로 보호받는다. 그림자 저주가 이 개체에게 영향을 주지 않는다. |
| [픽시의 축복](pixie-blessing.md) | • 픽시의 보호 마법 덕분에 그림자 저주가 이 크리처에게 영향을 줄 수 없다. |
| 그림자 저주 | • 광원이 없으면 매 턴 2d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다. 이 피해는 파티원이 그림자 저주의 영향을 받는 턴마다 **두 배**가 된다. |

## 각주

1. ↑ 모드 없이 패치 #8에서 촬영한 [영상 증거](https://www.youtube.com/watch?v=hTZFVH5-2Hxw&t=75)
