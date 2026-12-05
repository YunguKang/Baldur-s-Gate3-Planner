---
id: chilled
title_en: Chilled
title_ko: '오한'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Chilled
source_revision: 446352
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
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
- CHILLED
- CHILLED
---

# 오한 (Chilled)

**오한**

- 영향을 받은 개체는 [냉기](../core-rules/damage-types/cold.md) 피해에 [취약](../core-rules/resistances.md)해지고 [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 가진다.
- 오한 상태인 개체에 [젖음](wet.md)을 적용하면 지속 시간: 1 턴 동안 [빙결](frozen.md) 상태가 된다.

## 기술 정보

UID

`CHILLED`

[중첩 ID](../core-rules/conditions.md): `CHILLED`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 상태: 빙결

**[빙결](frozen.md)**

지속 시간: 1 턴

- 영향을 받은 개체는 얼음에 완전히 뒤덮여 [행동 불능](technical/incapacitated-status-group.md)이 된다. 타격, 천둥, 역장 피해를 받으면 얼음이 깨지며 상태가 끝난다.
- [타격](../core-rules/damage-types/bludgeoning.md), [천둥](../core-rules/damage-types/thunder.md), [역장](../core-rules/damage-types/force.md) 피해에 [취약](../core-rules/resistances.md)을 얻는다.
- [화염](../core-rules/damage-types/fire.md) 피해에 [저항](../core-rules/resistances.md)을 얻는다.
- [연소](burning.md)와 [서리로 뒤덮임](encrusted-with-frost.md)에 면역을 얻는다.

## 비고

- 상태를 적용하는 순서가 중요하다. 이미 젖은 대상에 오한을 걸어도 얼지 않는다. 먼저 오한을 걸고 그다음 젖게 해야 한다. 다만 이미 젖음과 오한 상태인 대상에 젖음을 적용하면 언다.
- [빙결](frozen.md) 상태의 지속 시간은 영향을 받은 크리처의 턴 시작 시에 줄어든다. 지속 시간이 1 턴뿐이므로, 빙결된 크리처의 턴 시작 시에 효과가 *즉시* 끝나 단 한 턴도 무력화하지 못한다.
  - [서리로 뒤덮임](encrusted-with-frost.md)으로 적용되면 [빙결](frozen.md)이 대신 2 턴(사실상 1 라운드 전체) 지속되므로 이 문제가 없다.

## 오한의 출처

- [오한의 반격](../features/passive/chilling-counter.md)
- [시대의 원소](../features/passive/elements-of-an-epoch.md)
- [교활한 냉기](../features/passive/insidious-cold.md)
- [차가운 포옹](../features/actions/cold-embrace.md)
- [얼음 역류](../features/actions/icy-regurgitation.md)
- [후려치기 (물 정령)](../features/actions/slam-water-elemental.md)
- [겨울의 일격](../features/actions/hiemal-strike.md)
