---
id: infernal-stun
title_en: Infernal Stun
title_ko: 지옥의 기절
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Infernal_Stun
source_revision: 443801
source_lastmod: '2026-11-28T13:55:28Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- LOW_RAPHAEL_STUNNED
---

# 지옥의 기절 (Infernal Stun)

**지옥의 기절**

- 이 크리처는 이동하거나 행동할 수 없으며, 라파엘은 이 크리처에게 [영혼 흡수](../spells/level-6/soul-drain.md)를 자유 사용할 수 있다.

[행동 불능](technical/incapacitated-status-group.md)

## 기술 정보

UID

`LOW_RAPHAEL_STUNNED`

[상태 그룹](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 이름과 달리 지옥의 기절은 [기절](stunned.md)보다는 [마비](paralysed.md)에 가깝게 작동한다.
- [발두란의 투구](../equipment/headwear/helm-of-balduran.md)의 기절 면역은 지옥의 기절을 막지 못한다.
- 라파엘이 집중으로 이 상태를 유지하므로, 그의 집중을 깨뜨리면 '제거'할 수 있다.

## 버그

- 툴팁에는 민첩 내성 굴림이 필요하다고 나오지만, 실제로는 지혜 내성 굴림이 필요하다.

## 지옥의 기절의 출처

- [신성 징벌](../spells/level-6/punish-divinity.md)
