---
id: poisoned-spider-meat
title_en: Poisoned (Spider Meat)
title_ko: 중독 (거미 고기)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Poisoned_(Spider_Meat)
source_revision: 447587
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SHA_SPIDERMEAT_POISONED
- POTION_OF_POISON
---

# 중독 (거미 고기) (Poisoned (Spider Meat))

> 이 문서는 2막에서 [거미 고기](../meta/spider-meat.md)를 핥으면 부여되는 상태를 다룬다. 일반 중독 상태는 [중독](poisoned.md) 참조. 다른 용법은 [중독 (동음이의)](../disambiguation/poisoned-disambiguation.md) 참조.

**중독**

- 턴마다 3d6 [독](../core-rules/damage-types/poison.md) 피해를 준다
- [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 턴 시작 시 [난이도](../core-rules/dice-rolls.md) 13 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)을 하며, 성공하면 상태가 끝난다.

[중독](technical/poisoned-status-group.md)

## 기술 정보

UID

`SHA_SPIDERMEAT_POISONED`

[중첩 ID](../core-rules/conditions.md): `POTION_OF_POISON`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 중독의 출처

- [거미 고기](../meta/spider-meat.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `POTION_OF_POISON`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 중독 | • 턴마다 3d6 [독](../core-rules/damage-types/poison.md) 피해를 준다<br>• [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• 턴 시작 시 [난이도](../core-rules/dice-rolls.md) 13 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)을 하며, 성공하면 상태가 끝난다. |
| [중독](poisoned-suspicious-poison.md) | • [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
