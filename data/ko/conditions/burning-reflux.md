---
id: burning-reflux
title_en: Burning Reflux
title_ko: '타오르는 역류증'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Burning_Reflux
source_revision: 442334
source_lastmod: '2026-11-28T13:56:00Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- Conditions without sources
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TWN_DISTILLERY_UNLOCK_FIRE
- TWN_DISTILLERY_ELEM_STATUS
---

# 타오르는 역류증 (Burning Reflux)

**타오르는 역류증**

- 화염 피해가 티소볼드의 특제 양조주에 불을 붙여, 그가 [불타는 역류](../features/actions/fiery-regurgitation.md)를 쓸 수 있게 되었다.

## 기술 정보

UID

`TWN_DISTILLERY_UNLOCK_FIRE`

[중첩 ID](../core-rules/conditions.md): `TWN_DISTILLERY_ELEM_STATUS`

[중첩 우선순위](../core-rules/conditions.md): 2

[추가 속성](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md)

## 부여:

- **[불타는 역류](../features/actions/fiery-regurgitation.md) (행동)**: 양조업자의 특제 술을 한 모금 마시면 그가 불을 토한다. (재충전: 턴마다.)

## 비고

- [광휘](../core-rules/damage-types/radiant.md) 피해도 이 상태를 발동시킨다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `TWN_DISTILLERY_ELEM_STATUS`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [산성 역류증](acid-reflux.md) | • 산성 피해가 티소볼드의 특제 양조주를 상하게 해, 그가 [산성 역류](../features/actions/acidic-regurgitation.md)를 쓸 수 있게 되었다. |
| 타오르는 역류증 | • 화염 피해가 티소볼드의 특제 양조주에 불을 붙여, 그가 [불타는 역류](../features/actions/fiery-regurgitation.md)를 쓸 수 있게 되었다. |
| [냉기 역류증](cold-reflux.md) | • 냉기 피해가 티소볼드의 특제 양조주를 차갑게 식혀, 그가 [얼음 역류](../features/actions/icy-regurgitation.md)를 쓸 수 있게 되었다. |
| [전기 역류증](electrified-reflux.md) | • 번개 피해가 티소볼드의 특제 양조주를 충전시켜, 그가 [전기 역류](../features/actions/electrified-regurgitation.md)를 쓸 수 있게 되었다. |
| [가스 역류증](gaseous-reflux.md) | • 물리 공격이 티소볼드의 특제 양조주에 가스를 더해, 그가 [포효하는 트림](../features/actions/roaring-belch.md)을 쓸 수 있게 되었다. |
| [부패 역류증](rotten-reflux.md) | • 사령 피해가 티소볼드의 특제 양조주를 상하게 해, 그가 [부패 역류](../features/actions/rotting-regurgitation.md)를 쓸 수 있게 되었다. |
| [독성 역류증](toxic-reflux.md) | • 독 피해가 티소볼드의 특제 양조주를 오염시켜, 그가 [맹독 역류](../features/actions/venomous-regurgitation.md)를 쓸 수 있게 되었다. |
