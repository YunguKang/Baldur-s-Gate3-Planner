---
id: compelled-to-duel
title_en: Compelled to Duel
title_ko: '결투 강요당함'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Compelled_to_Duel
source_revision: 446396
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_LEGENDARY_COMPELLED_DUEL
- COMPELLED_DUEL
---

# 결투 강요당함 (Compelled to Duel)

**결투 강요당함**

- 시전자 외의 대상에 대한 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. 결투자에게 맞으면 [출혈](bleeding.md)이 시작될 수 있다.

## 기술 정보

UID

`MAG_LEGENDARY_COMPELLED_DUEL`

[중첩 ID](../core-rules/conditions.md): `COMPELLED_DUEL`

[상태 그룹](../core-rules/status-groups.md): [SG_Taunted](technical/sg-taunted.md)

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md), [LoseControlFriendly](technical/status-properties-losecontrolfriendly.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향을 받은 파티원은 게임 AI가 완전히 조종하며, 예상치 못한 방식으로 행동할 수 있다.
- "결투자"는 [결투가의 특권](../equipment/weapons/duellists-prerogative.md)의 원래 이름이었다. 따라서 이 상태로 출혈을 걸려면 결투가의 특권으로 공격해야 한다.

## 버그

- 이 상태는 [결투 강요](compelled-duel-condition.md)를 상위 상태로 사용하지만, 시전자 외의 대상에 대해 공격자에게 불리점을 부과하는 검사를 바꾸지 않는다. 그 결과 공격자는 이 효과의 시전자를 포함한 *모든* 대상에 대해 불리점을 받는다.

## 결투 강요당함의 출처

- [결투 신청](../features/actions/challenge-to-duel.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `COMPELLED_DUEL`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [결투 강요](compelled-duel-condition.md) | • 시전자 외의 대상에 대한 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| 결투 강요당함 | • 시전자 외의 대상에 대한 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. 결투자에게 맞으면 [출혈](bleeding.md)이 시작될 수 있다. |
