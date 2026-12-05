---
id: compelled-duel-condition
title_en: Compelled Duel (condition)
title_ko: 결투 강요 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Compelled_Duel_(condition)
source_revision: 446395
source_lastmod: '2026-11-28T13:54:38Z'
retrieved: '2026-12-02'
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
- COMPELLED_DUEL
- COMPELLED_DUEL
---

# 결투 강요 (상태) (Compelled Duel (condition))

**결투 강요**

- 시전자가 아닌 대상에 대한 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다.

## 기술 정보

UID

`COMPELLED_DUEL`

[중첩 ID](../core-rules/conditions.md): `COMPELLED_DUEL`

[상태 그룹](../core-rules/status-groups.md): [SG_Taunted](technical/sg-taunted.md)

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md), [LoseControlFriendly](technical/status-properties-losecontrolfriendly.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향을 받은 파티원은 게임의 AI가 전적으로 조종하며, 예상치 못한 방식으로 행동할 수 있다.

## 결투 강요의 출처

- [결투 강요](../spells/level-1/compelled-duel.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `COMPELLED_DUEL`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 결투 강요 | • 시전자가 아닌 대상에 대한 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [결투 강요당함](compelled-to-duel.md) | • 시전자가 아닌 대상에 대한 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. 결투자에게 맞으면 [출혈](bleeding.md) 상태가 될 수 있다. |
