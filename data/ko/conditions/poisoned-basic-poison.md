---
id: poisoned-basic-poison
title_en: Poisoned (Basic Poison)
title_ko: 중독 (기본 독)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Poisoned_(Basic_Poison)
source_revision: 447586
source_lastmod: '2026-11-28T13:57:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack priority (temp)
- Has status groups
- Has tick type
- Has stack type
- Has status properties
- Conditions
uids:
- POISON_SIMPLE_CONDITION
- POISON_SIMPLE_CONDITION
---

# 중독 (기본 독) (Poisoned (Basic Poison))

> 이 문서는 [기본 독](../items/consumables/basic-poison.md)이 부여하는 상태를 다룬다. 일반 중독 상태는 [중독](poisoned.md) 문서를 참고. 다른 용법은 [중독 (동음이의)](../disambiguation/poisoned-disambiguation.md) 문서를 참고.

**중독**

- [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 턴 종료 시 [난이도](../core-rules/dice-rolls.md) 11 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하면 끝난다.

[중독](technical/poisoned-status-group.md)

## 기술 정보

UID

`POISON_SIMPLE_CONDITION`

[중첩 ID](../core-rules/conditions.md): `POISON_SIMPLE_CONDITION`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[이미 적용된 경우](../core-rules/conditions.md): 적용하지 않음

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 중독의 출처

- [기본 독 도포](coated-in-basic-poison.md)
