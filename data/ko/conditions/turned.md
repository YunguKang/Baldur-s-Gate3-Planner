---
id: turned
title_en: Turned
title_ko: 퇴치됨
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Turned
source_revision: 445582
source_lastmod: '2026-11-28T13:54:17Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions
uids:
- TURNED
---

# 퇴치됨 (Turned)

**퇴치됨**

- 퇴치된 크리처는 자신의 턴에 자신을 퇴치한 크리처에게서 최대한 멀리 이동하려 해야 한다.
- 그 크리처와 9 m (30 ft) 이내의 공간으로 스스로 이동할 수 없다.
- 또한 [반응](../core-rules/resources.md)을 할 수 없다.
- [행동](../core-rules/resources.md)으로는 [질주](../features/actions/dash.md) 행동만 사용하거나, 이동을 막는 효과에서 벗어나려는 시도만 할 수 있다.
- **이 상태는 피해를 받으면 끝난다.**

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `TURNED`

[상태 그룹](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md), [SG_Fleeing](technical/fleeing-status-group.md)

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 퇴치됨은 반응 자원의 사용만 막는다. 다른 유형의 [반응](../core-rules/reactions.md)은 막지 않는다.

## 퇴치됨의 출처

- [축성된 무기](../features/passive/sanctified-weapon.md)
- [신앙 없는 자 퇴치](../features/actions/turn-the-faithless.md)
- [부정한 존재 퇴치](../features/actions/turn-the-unholy.md)
- [언데드 퇴치](../features/actions/turn-undead.md)
- [신성한 탄약](../features/actions/sacred-munitions.md)
