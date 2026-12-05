---
id: confused
title_en: Confused
title_ko: 혼란
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Confused
source_revision: 446398
source_lastmod: '2026-11-28T13:54:22Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- CONFUSION
- MADNESS
---

# 혼란 (Confused)

**혼란**

- 영향받은 개체는 모두에게 [적대적](../core-rules/hostile.md)이 되고, 정처 없이 돌아다니며, 멍한 상태로 가끔 턴을 건너뛴다

## 기술 정보

UID

`CONFUSION`

[중첩 ID](../core-rules/conditions.md): `MADNESS`

[상태 그룹](../core-rules/status-groups.md): [SG_Confused](technical/sg-confused.md)

[중첩 우선순위](../core-rules/conditions.md): 2

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, AI는 예상치 못한 방식으로 행동할 수 있다.

## 혼란의 출처

- [전염성 광기](../features/passive/infectious-madness.md)
- [신기루의 흉터](../features/passive/scar-of-mirages.md)
- [적의의 비명](../features/actions/animus-screech.md)
- [혼란](../spells/level-4/confusion.md)
- [당혹스러운 형상](../spells/level-5/disconcerting-visage.md)
- [당혹스러운 형상 (전술가)](../spells/level-5/disconcerting-visage-tactician.md)
- [정신 비명](../features/actions/mind-screech.md)
- [롤란의 색 분사](../spells/level-1/rolans-colour-spray.md)
- [상실의 통곡 (조수)](../spells/level-4/wail-of-loss-assistant.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `MADNESS`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 혼란 | • 영향받은 개체는 모두에게 [적대적](../core-rules/hostile.md)이 되고, 정처 없이 돌아다니며, 멍한 상태로 가끔 턴을 건너뛴다 |
| [실성의 입맞춤](insanitys-kiss-condition.md) | • 상태가 지속되는 동안 다른 모든 크리처에게 [적대적](../core-rules/hostile.md)이다. |
| [광기](madness.md) | • 주변의 모두에게 [적대적](../core-rules/hostile.md)이다. |
