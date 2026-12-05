---
id: luring-song-condition
title_en: Luring Song (condition)
title_ko: 유인의 노래 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Luring_Song_(condition)
source_revision: 447022
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LURING_SONG_AURA_VICTIM
- LURING_SONG
---

# 유인의 노래 (상태) (Luring Song (condition))

**유인의 노래**

- 영향받은 개체는 매 턴 지혜 [내성 굴림](../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 하피의 노래에 [유인됨](lured.md) 상태가 된다.
- 성공하면 2 턴 동안 [노래에 저항함](resisted-the-song.md) 상태를 얻는다.

## 기술 정보

UID

`LURING_SONG_AURA_VICTIM`

[중첩 ID](../core-rules/conditions.md): `LURING_SONG`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## 상태: 유인됨

**[유인됨](lured.md)**

- 영향받은 개체는 하피의 유인하는 선율에 이끌려 자신의 턴을 하피에게 다가가는 데 쓰며, 다른 하피들의 기회 공격을 유발할 수 있다.
- 영향받은 개체는 자신의 턴 시작 시 [난이도](../core-rules/dice-rolls.md) 13 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 유인된 상태로 남는다.
- 피해를 받거나 [밀쳐짐](../features/actions/shove.md)을 당하면 상태가 제거된다.

## 상태: 노래에 저항함

**[노래에 저항함](resisted-the-song.md)**

- 영향받은 개체는 하피의 [유인의 노래](../features/actions/luring-song.md)에 대한 [내성 굴림](../core-rules/saving-throws.md)에 성공했으며 2 턴 동안 그 효과에 면역이다.

## 유인의 노래의 출처

- [노래](singing.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `LURING_SONG`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [유인됨](lured.md) | • 영향받은 개체는 하피의 유인하는 선율에 이끌려 자신의 턴을 하피에게 다가가는 데 쓰며, 다른 하피들의 기회 공격을 유발할 수 있다.<br>• 영향받은 개체는 자신의 턴 시작 시 [난이도](../core-rules/dice-rolls.md) 13 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 유인된 상태로 남는다.<br>• 피해를 받거나 [밀쳐짐](../features/actions/shove.md)을 당하면 상태가 제거된다. |
| 유인의 노래 | • 영향받은 개체는 매 턴 지혜 [내성 굴림](../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 하피의 노래에 [유인됨](lured.md) 상태가 된다.<br>• 성공하면 2 턴 동안 [노래에 저항함](resisted-the-song.md) 상태를 얻는다. |
| [노래에 저항함](resisted-the-song.md) | • 영향받은 개체는 하피의 [유인의 노래](../features/actions/luring-song.md)에 대한 [내성 굴림](../core-rules/saving-throws.md)에 성공했으며 2 턴 동안 그 효과에 면역이다. |
