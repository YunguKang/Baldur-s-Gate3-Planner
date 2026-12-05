---
id: pixie-blessing
title_en: Pixie Blessing
title_ko: '픽시의 축복'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Pixie_Blessing
source_revision: 447579
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- Condition pages dual source sections
- Has stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- GLO_PIXIESHIELD
- SCL_SAFE
---

# 픽시의 축복 (Pixie Blessing)

**픽시의 축복**

- 픽시의 보호 마법 덕분에 [그림자 저주](shadow-curse-condition.md)가 이 크리처에게 영향을 주지 못한다.

## 기술 정보

UID

`GLO_PIXIESHIELD`

[중첩 ID](../core-rules/conditions.md): `SCL_SAFE`

[이미 적용된 경우](../core-rules/conditions.md): 적용하지 않음

[중첩 우선순위](../core-rules/conditions.md): 20

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 픽시의 축복의 출처

- [카르니스](../creatures/karniss.md)의 [달 등불](../equipment/weapons/moonlantern.md)에서 [돌리 돌리 돌리](../creatures/dolly-dolly-dolly.md)를 풀어 주면 받는다.

## 비고

- 권역을 옮기면([1막](../quests/acts/act-one.md)과 [2막](../quests/acts/act-two.md) 사이를 오가는 경우 등) 이 상태를 잃을 수 있다. [세공된 페이와일드 종](../items/other/filigreed-feywild-bell.md)과 상호작용해 돌리 돌리 돌리와 대화하고 축복을 다시 달라고 정중히 부탁하면 다시 받을 수 있다.
- 효과는 [달 등불](../equipment/weapons/moonlantern.md) 버프 및 [문라이즈 탑](../locations/moonrise-towers.md)을 둘러싼 [달 방패](https://bg3.wiki/wiki/Moonshield_(condition))와 동일하다. 다만 픽시의 축복은 무기 슬롯을 차지하지 않아 더 편리하다.

## 픽시의 축복의 추가 출처

- [세공된 페이와일드 종](../items/other/filigreed-feywild-bell.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SCL_SAFE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [달 방패](moonshield.md) | • [달 등불](../equipment/weapons/moonlantern.md) 또는 [그림자 등불](../equipment/weapons/shadow-lantern.md)의 빛으로 보호받는다. [그림자 저주](shadow-curse-condition.md)가 이 개체에게 영향을 주지 않는다. |
| 픽시의 축복 | • 픽시의 보호 마법 덕분에 [그림자 저주](shadow-curse-condition.md)가 이 크리처에게 영향을 주지 못한다. |
| [그림자 저주](shadow-curse-condition.md) | • 광원이 없으면 턴마다 2d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다. 이 피해는 파티원이 그림자 저주의 영향을 받는 턴마다 **두 배**가 된다. |
