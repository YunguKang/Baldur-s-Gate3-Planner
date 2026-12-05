---
id: frozen
title_en: Frozen
title_ko: 빙결
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Frozen
source_revision: 446759
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Vulnerable to Bludgeoning
- Vulnerable to Thunder
- Vulnerable to Force
- Resistant to all Fire
- Has status groups
- Has status properties
- Conditions
uids:
- FROZEN
---

# 빙결 (Frozen)

**빙결**

- 영향받은 개체는 얼음에 완전히 뒤덮여 [행동 불능](technical/incapacitated-status-group.md) 상태가 된다. 타격, 천둥, 역장 피해를 받으면 얼음이 부서지며 상태가 끝난다.
- [타격](../core-rules/damage-types/bludgeoning.md), [천둥](../core-rules/damage-types/thunder.md), [역장](../core-rules/damage-types/force.md) 피해에 [취약](../core-rules/resistances.md)해진다.
- [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 얻는다.
- [연소](burning.md)와 [서리로 뒤덮임](encrusted-with-frost.md)에 면역을 얻는다.

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UID

`FROZEN`

[상태 그룹](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md), [SG_Incapacitated](technical/incapacitated-status-group.md)

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 대상을 [오한](chilled.md) 상태로 만든 뒤 [젖음](wet.md) 상태로 만들면 걸 수 있으며, 두 상태를 대체한다. 반대 순서로 상태를 적용하면 작동하지 않는다.
- 취약은 게임 내 툴팁에 언급되지 않는다.

## 빙결의 출처

- [오한](chilled.md)
- [서리로 뒤덮임](encrusted-with-frost.md)
