---
id: gaseous-reflux
title_en: Gaseous Reflux
title_ko: '가스 역류증'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Gaseous_Reflux
source_revision: 443544
source_lastmod: '2026-11-28T13:56:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TWN_DISTILLERY_UNLOCK_PHYSICAL
- TWN_DISTILLERY_ELEM_STATUS
---

# 가스 역류증 (Gaseous Reflux)

**가스 역류증**

- 물리 공격으로 티소볼드의 특제 양조주에 가스가 찼다. 티소볼드는 [포효하는 트림](../features/actions/roaring-belch.md)을 사용할 수 있다.

## 기술 정보

UID

`TWN_DISTILLERY_UNLOCK_PHYSICAL`

[중첩 ID](../core-rules/conditions.md): `TWN_DISTILLERY_ELEM_STATUS`

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md)

## 부여:

- **[포효하는 트림](../features/actions/roaring-belch.md) (행동)**: 엄청난 트림을 내뿜어 주변의 물체와 크리처를 5 m / 17 ft 밀어낼 수 있다. (재충전: 턴마다.)

## 가스 역류증 상태를 가진 크리처

- [티소볼드 쏜](../creatures/thisobald-thorm.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `TWN_DISTILLERY_ELEM_STATUS`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [산성 역류증](acid-reflux.md) | • 산성 피해로 티소볼드의 특제 양조주가 상했다. 티소볼드는 [산성 역류](../features/actions/acidic-regurgitation.md)를 사용할 수 있다. |
| [타오르는 역류증](burning-reflux.md) | • 화염 피해로 티소볼드의 특제 양조주에 불이 붙었다. 티소볼드는 [불타는 역류](../features/actions/fiery-regurgitation.md)를 사용할 수 있다. |
| [냉기 역류증](cold-reflux.md) | • 냉기 피해로 티소볼드의 특제 양조주가 차갑게 식었다. 티소볼드는 [얼음 역류](../features/actions/icy-regurgitation.md)를 사용할 수 있다. |
| [전기 역류증](electrified-reflux.md) | • 번개 피해로 티소볼드의 특제 양조주에 전기가 충전되었다. 티소볼드는 [전기 역류](../features/actions/electrified-regurgitation.md)를 사용할 수 있다. |
| 가스 역류증 | • 물리 공격으로 티소볼드의 특제 양조주에 가스가 찼다. 티소볼드는 [포효하는 트림](../features/actions/roaring-belch.md)을 사용할 수 있다. |
| [부패 역류증](rotten-reflux.md) | • 사령 피해로 티소볼드의 특제 양조주가 상했다. 티소볼드는 [부패 역류](../features/actions/rotting-regurgitation.md)를 사용할 수 있다. |
| [독성 역류증](toxic-reflux.md) | • 독 피해로 티소볼드의 특제 양조주가 오염되었다. 티소볼드는 [맹독 역류](../features/actions/venomous-regurgitation.md)를 사용할 수 있다. |

## 간단 미리보기

[포효하는 트림](../features/actions/roaring-belch.md)을 사용할 수 있다.
