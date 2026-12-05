---
id: madness
title_en: Madness
title_ko: 광기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Madness
source_revision: 447023
source_lastmod: '2026-11-28T13:54:41Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- MADNESS
- MADNESS
---

# 광기 (Madness)

**광기**

- 주변의 모두에게 [적대적](../core-rules/hostile.md)이다.

## 기술 정보

UID

`MADNESS`

[중첩 ID](../core-rules/conditions.md): `MADNESS`

[상태 그룹](../core-rules/status-groups.md): [SG_Mad](technical/sg-mad.md)

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향을 받은 파티원은 게임의 AI가 완전히 조종하며, 예상치 못한 방식으로 행동할 수 있다.

## 광기의 출처

- [예노그후의 선물](yeenoghus-gift-condition.md)
- [공포의 해골 도리깨](../equipment/weapons/flail-of-dread-skulls.md)
- [독성 분비물](../features/passive/toxic-secretions.md)
- [다중 공격 (플린드)](../features/actions/multiattack-flind.md)
- [광기의 도리깨](../features/actions/flail-of-madness.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `MADNESS`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [혼란](confused.md) | • 영향을 받은 개체는 모두에게 [적대적](../core-rules/hostile.md)이며, 정처 없이 돌아다니고, 멍한 상태로 가끔 턴을 건너뛴다 |
| [실성의 입맞춤](insanitys-kiss-condition.md) | • 상태가 지속되는 동안 다른 모든 크리처에게 [적대적](../core-rules/hostile.md)이다. |
| 광기 | • 주변의 모두에게 [적대적](../core-rules/hostile.md)이다. |
