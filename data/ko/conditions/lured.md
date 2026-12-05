---
id: lured
title_en: Lured
title_ko: 유인됨
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Lured
source_revision: 447021
source_lastmod: '2026-11-28T13:54:38Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Condition pages with honour properties
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LURING_SONG
- LURING_SONG
---

# 유인됨 (Lured)

**유인됨**

- 영향받은 개체는 하피의 유혹하는 선율에 이끌려 자신의 턴을 하피에게 다가가는 데 쓰며, 이때 다른 하피들의 기회 공격을 유발할 수 있다.
- 영향받은 개체는 자신의 턴 시작 시 [난이도](../core-rules/dice-rolls.md) 13 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 유인된 상태로 남는다.
- 피해를 받거나 [밀쳐짐](../features/actions/shove.md)을 당하면 이 상태가 해제된다.

[매혹](technical/charmed-status-group.md)

### 명예 모드

명예 모드에서는 지혜 내성 굴림의 난이도가 15이다.

## 기술 정보

UID

`LURING_SONG`

[중첩 ID](../core-rules/conditions.md): `LURING_SONG`

[상태 그룹](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_ScriptedPeaceBehaviour](technical/sg-scriptedpeacebehaviour.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [ForceOverhead](technical/status-properties-forceoverhead.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, AI는 예상치 못한 방식으로 행동할 수 있다.

## 유인됨의 출처

- [유인의 노래](luring-song-condition.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `LURING_SONG`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 유인됨 | • 영향받은 개체는 하피의 유혹하는 선율에 이끌려 자신의 턴을 하피에게 다가가는 데 쓰며, 이때 다른 하피들의 기회 공격을 유발할 수 있다.<br>• 영향받은 개체는 자신의 턴 시작 시 [난이도](../core-rules/dice-rolls.md) 13 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 유인된 상태로 남는다.<br>• 피해를 받거나 [밀쳐짐](../features/actions/shove.md)을 당하면 이 상태가 해제된다. |
| [유인의 노래](luring-song-condition.md) | • 영향받은 개체는 매 턴 지혜 [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 하피의 노래에 유인됨 상태가 된다.<br>• 성공하면 2턴 동안 [노래에 저항함](resisted-the-song.md) 상태를 얻는다. |
| [노래에 저항함](resisted-the-song.md) | • 영향받은 개체는 하피의 [유인의 노래](../features/actions/luring-song.md)에 대한 [내성 굴림](../core-rules/saving-throws.md)에 성공하여 2턴 동안 그 효과에 면역이다. |
