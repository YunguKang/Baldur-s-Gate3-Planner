---
id: lycanthropic-fury
title_en: Lycanthropic Fury
title_ko: 수인의 분노
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Lycanthropic_Fury
source_revision: 443954
source_lastmod: '2026-11-28T13:57:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Conditions without sources
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
uids:
- WEREWOLF_RAGE
- WEREWOLF_RAGE
---

# 수인의 분노 (Lycanthropic Fury)

**수인의 분노**

- [근력](../core-rules/abilities/strength.md)이 4 증가하고 [방어력](../core-rules/armour-class.md)이 2 감소한다.

바바리안이 지난 턴 이후 적을 공격하지 않았거나 피해를 받지 않았다면 격노가 일찍 끝난다.

## 기술 정보

UID

`WEREWOLF_RAGE`

[중첩 ID](../core-rules/conditions.md): `WEREWOLF_RAGE`

[상태 그룹](../core-rules/status-groups.md): [SG_Rage](technical/sg-rage.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 버그

- [늑대인간](../creatures/werewolf-creature.md)은 피해를 받아 생명력이 30% 아래로 떨어질 때 이 상태를 받게 되어 있지만, 컨텍스트 오류 때문에 실제로는 *공격자*의 생명력이 30% 아래여야 한다.
- 툴팁은 [바바리안](https://bg3.wiki/wiki/Barbarians)과 [격노](rage-condition.md)의 조기 종료를 언급하지만, 둘 다 이 상태에는 해당하지 않는다.
