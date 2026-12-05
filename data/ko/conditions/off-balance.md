---
id: off-balance
title_en: Off Balance
title_ko: 균형 상실
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Off_Balance
source_revision: 447528
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- OFF_BALANCED
- OFF_BALANCED
---

# 균형 상실 (Off Balance)

> *이 문서는 주문과 무기 행동 [현란한 공격](../features/actions/flourish.md), [돌진 공격](../features/actions/rush-attack.md)이 적용하는 상태를 다룬다. [거대한 가르기](../features/actions/gargantuan-cleave.md)가 적용하는 균형 상실은 [균형 상실 (초대형 가르기)](off-balance-gargantuan-cleave.md)를 참고*.

**균형 상실**

- 영향받은 개체는 [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받고, 이 개체를 대상으로 한 [명중 굴림](../core-rules/attacks.md)은 [이점](../core-rules/advantage.md)을 얻는다.
- 피해를 받거나 [도움받음](../features/actions/help.md) 상태가 되면 제거된다.

## 기술 정보

UID

`OFF_BALANCED`

[중첩 ID](../core-rules/conditions.md): `OFF_BALANCED`

[상태 그룹](../core-rules/status-groups.md): [SG_Helpable_Condition](technical/sg-helpable-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 균형 상실의 출처

- [돌풍 두루마리](../items/consumables/scroll-of-gust-of-wind.md)
- [돌풍](../spells/level-2/gust-of-wind.md)
- [질풍 정령의 돌진](../features/actions/rush-of-the-gale-spirits.md)
- [현란한 공격](../features/actions/flourish.md)
- [돌진 공격](../features/actions/rush-attack.md)
- [산들바람 파쇄](../features/actions/zephyr-break.md)
