---
id: hold-monster-condition
title_en: Hold Monster (condition)
title_ko: 괴물 포박 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hold_Monster_(condition)
source_revision: 446860
source_lastmod: '2026-11-28T13:56:50Z'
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
- HOLD_MONSTER
---

# 괴물 포박 (상태) (Hold Monster (condition))

**괴물 포박**

- 영향받은 개체는 [이동](../core-rules/resources.md)할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다.
- 이 개체를 대상으로 한 공격은 [이점](../core-rules/advantage.md)을 얻는다.
- 공격자가 3 m (10 ft) 이내에 있으면 이 개체를 대상으로 한 공격은 항상 [치명타](../core-rules/critical-hit.md)가 된다.
- 영향받은 개체는 모든 [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 자동으로 실패한다.
- 매 턴 종료 시 영향받은 개체는 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)을 한다. 내성 굴림에 성공하면 상태가 제거된다.

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UID

`HOLD_MONSTER`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 괴물 포박의 출처

- [괴물 포박 두루마리](../items/consumables/scroll-of-hold-monster.md)
- [괴물 포박](../spells/level-5/hold-monster.md)
