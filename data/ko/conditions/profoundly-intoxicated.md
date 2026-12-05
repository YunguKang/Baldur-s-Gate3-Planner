---
id: profoundly-intoxicated
title_en: Profoundly Intoxicated
title_ko: 만취
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Profoundly_Intoxicated
source_revision: 447609
source_lastmod: '2026-11-28T13:56:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Conditions without sources
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TWN_DISTILLERY_DRUNK_02
- TWN_DISTILLERY_DRUNK_STATUS
---

# 만취 (Profoundly Intoxicated)

**만취**

- 티소볼드는 과음으로 정신을 잃기 직전이다.
- 매력 및 민첩 [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받으며, 환각이 계속된다.

## 기술 정보

UID

`TWN_DISTILLERY_DRUNK_02`

[중첩 ID](../core-rules/conditions.md): `TWN_DISTILLERY_DRUNK_STATUS`

[상태 그룹](../core-rules/status-groups.md): [SG_Drunk](technical/sg-drunk.md)

[중첩 우선순위](../core-rules/conditions.md): 2

[추가 속성](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `TWN_DISTILLERY_DRUNK_STATUS`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [의식 잃음](blacked-out.md) | • 티소볼드는 자신이 빚은 술을 지나치게 마셨다. [방어력](../core-rules/armour-class.md)에 -5 페널티를 받고 참격, 관통, 타격, 천둥 피해에 [취약](../core-rules/resistances.md)하다. |
| [적당히 취함](moderately-inebriated.md) | • 특제 술을 한 모금 마실 때마다 티소볼드는 더 취한다.<br>• 매력 및 민첩 [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받으며, 임프의 환각을 보기 시작했다. |
| 만취 | • 티소볼드는 과음으로 정신을 잃기 직전이다.<br>• 매력 및 민첩 [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받으며, 환각이 계속된다. |
