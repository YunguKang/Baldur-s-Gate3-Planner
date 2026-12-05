---
id: encumbered
title_en: Encumbered
title_ko: 과적
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Encumbered
source_revision: 442784
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- ENCUMBERED_LIGHT
- ENCUMBERED
---

# 과적 (Encumbered)

**과적**

- 너무 많은 무게를 들고 있다.
- [이동 속도](../core-rules/resources.md)가 감소하고 [도약](../features/actions/jump.md) 거리가 절반이 된다.

## 기술 정보

UID

`ENCUMBERED_LIGHT`

[중첩 ID](../core-rules/conditions.md): `ENCUMBERED`

[지속 시간 감소](../core-rules/conditions.md): N/A

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## 과적의 출처

- [운반 한도](../core-rules/carrying-capacity.md)의 80%를 넘긴 파티원은 이 상태를 받는다.

## 비고

- 나열된 효과 외에, 이 상태는 캐릭터의 걷는 애니메이션을 느리게 한다.
- 이 상태는 실제로 이동 속도를 줄이지는 않는다. 대신 이동 비용에 1.5를 곱한다 ([이동 속도](../core-rules/resources.md)가 9 m (30 ft)인 캐릭터라면 이동 거리 3 m (10 ft)를 잃는 것과 같다).

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `ENCUMBERED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 과적 | • 너무 많은 무게를 들고 있다.<br>• [이동 속도](../core-rules/resources.md)가 감소하고 [도약](../features/actions/jump.md) 거리가 절반이 된다. |
| [심한 과적](heavily-encumbered.md) | • 지나치게 많은 무게를 들고 있다.<br>• [이동 속도](../core-rules/resources.md)가 크게 감소하고, 더는 기어오르거나 [도약](../features/actions/jump.md)할 수 없다. 또한 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md), 그리고 근력·민첩·건강 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
