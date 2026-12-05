---
id: heavily-encumbered
title_en: Heavily Encumbered
title_ko: '심한 과적'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Heavily_Encumbered
source_revision: 443670
source_lastmod: '2026-11-28T13:54:16Z'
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
- ENCUMBERED_HEAVY
- ENCUMBERED
---

# 심한 과적 (Heavily Encumbered)

**심한 과적**

- 지나치게 많은 무게를 들고 있다.
- [이동 속도](../core-rules/resources.md)가 크게 감소하며, 더 이상 기어오르거나 [도약](../features/actions/jump.md)할 수 없다. 또한 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md), 그리고 근력, 민첩, 건강 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.

## 기술 정보

UID

`ENCUMBERED_HEAVY`

[중첩 ID](../core-rules/conditions.md): `ENCUMBERED`

[지속 시간 감소](../core-rules/conditions.md): N/A

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## 심한 과적의 출처

- [운반 한도](../core-rules/carrying-capacity.md)의 93.33%를 초과한 파티원이 이 상태를 받는다.

## 비고

- 나열된 효과 외에도, 이 상태는 캐릭터의 걷는 애니메이션을 크게 느리게 만든다.
- 이 상태는 실제로 이동 속도를 줄이지 않는다. 대신 이동 비용을 3배로 늘린다 ([이동 속도](../core-rules/resources.md)가 9 m (30 ft)인 캐릭터가 이동 거리 6 m (20 ft)를 잃는 것과 같다).

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `ENCUMBERED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [과적](encumbered.md) | • 너무 많은 무게를 들고 있다.<br>• [이동 속도](../core-rules/resources.md)가 감소하고 [도약](../features/actions/jump.md) 거리가 절반이 된다. |
| 심한 과적 | • 지나치게 많은 무게를 들고 있다.<br>• [이동 속도](../core-rules/resources.md)가 크게 감소하며, 더 이상 기어오르거나 [도약](../features/actions/jump.md)할 수 없다. 또한 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md), 그리고 근력, 민첩, 건강 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
