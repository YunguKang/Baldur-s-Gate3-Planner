---
id: hold-person-condition
title_en: Hold Person (condition)
title_ko: 인간형 포박 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hold_Person_(condition)
source_revision: 446861
source_lastmod: '2026-11-28T13:54:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- HOLD_PERSON
- HOLD_PERSON_MONK
---

# 인간형 포박 (상태) (Hold Person (condition))

**인간형 포박**

- 영향을 받은 개체는 [이동](../core-rules/resources.md)할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 사용할 수 없다.
- 이 개체에 대한 공격은 [명중 굴림](../core-rules/attacks.md)에 자동으로 성공한다.
- 공격자가 사거리: 3 m (10 ft) 내에 있으면 이 개체에 대한 공격은 항상 [치명타](../core-rules/critical-hit.md)가 된다.
- 영향을 받은 개체는 모든 [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 자동으로 실패한다.
- 영향을 받은 개체는 매 턴 종료 시 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)을 한다. 성공하면 상태가 제거된다.

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UIDs

`HOLD_PERSON`

`HOLD_PERSON_MONK`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 인간형 포박의 출처

- [인간형 포박 두루마리](../items/consumables/scroll-of-hold-person.md)
- [북풍의 움켜쥠](../features/actions/clench-of-the-north-wind.md)
- [공포의 포옹](../features/actions/dread-embrace.md)
- [인간형 포박](../spells/level-2/hold-person.md)
