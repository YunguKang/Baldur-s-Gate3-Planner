---
id: ghastly-fume
title_en: Ghastly Fume
title_ko: 섬뜩한 악취
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Ghastly_Fume
source_revision: 446776
source_lastmod: '2026-11-28T13:55:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Conditions
uids:
- STENCH_GHAST
- STENCH_GHAST
---

# 섬뜩한 악취 (Ghastly Fume)

**섬뜩한 악취**

영향을 받은 개체의 고약한 악취가 자극적인 구름을 만들어 주변의 모든 크리처를 [메스꺼움](nauseous.md) 상태로 만든다.

## 기술 정보

UID

`STENCH_GHAST`

[중첩 ID](../core-rules/conditions.md): `STENCH_GHAST`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

## 범위: 악취 구름

**[악취 구름](../core-rules/surfaces/stinking-cloud-cloud.md)**지속 시간: 10턴 이 구름에 갇힌 크리처는 고약한 냄새 때문에 행동을 하지 못할 수 있다. 유형: [구름](../core-rules/areas.md) 상태: 메스꺼움 **[메스꺼움](nauseous.md)**[건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md) ([주문 내성 난이도](../core-rules/dice-rolls.md)) • [행동](../core-rules/resources.md)을 할 수 없다

## 비고

- 크리처에게 [젖음](wet.md) 상태가 적용되면 이 상태는 자동으로 제거된다.

## 섬뜩한 악취의 출처

- [악취](../features/actions/stench.md)
