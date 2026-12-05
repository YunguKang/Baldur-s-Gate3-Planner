---
id: singing
title_en: Singing
title_ko: '노래'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Singing
source_revision: 447841
source_lastmod: '2026-11-28T13:55:06Z'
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
- LURING_SONG_AURA
- SILENCED
---

# 노래 (Singing)

**노래**

- 하피가 마법의 선율로 주변 크리처를 [유인](luring-song-condition.md)한다.
- 하피가 행동 불능이 되거나 집중을 잃으면 노래가 끝난다.

## 기술 정보

UID

`LURING_SONG_AURA`

[중첩 ID](../core-rules/conditions.md): `SILENCED`

[상태 그룹](../core-rules/status-groups.md): [SG_DropForNonMutingDialog](technical/sg-dropfornonmutingdialog.md)

[중첩 우선순위](../core-rules/conditions.md): 0

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 상태: 유인의 노래

**[유인의 노래](luring-song-condition.md)**

반경: 30 m (100 ft)

- 영향받은 개체는 매 턴 지혜 [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 하피의 노래에 [유인됨](lured.md) 상태가 된다.
- 성공하면 2턴 동안 [노래에 저항함](resisted-the-song.md) 상태를 얻는다.

## 비고

- 이 상태는 [추가 행동](../core-rules/resources.md), [이동 속도](../core-rules/resources.md), [반응](../core-rules/resources.md)의 사용도 막는다.

## 노래의 출처

- [유인의 노래](../features/actions/luring-song.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `SILENCED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [목 졸림](garrotted.md) | • 영향받은 개체가 교살 줄에 목이 졸리고 있다. [침묵](silenced.md) 상태가 되며 턴마다 3d6 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 받는다.<br>• 이 상태가 끝날 때까지 개체와 목을 조르는 자 모두 이동할 수 없다.<br>• 개체와 목을 조르는 자가 강제로 5 m (17 ft) 넘게 떨어지면 이 상태가 끝난다. |
| [침묵](silenced.md) | • 크리처는 말을 하거나 음성 구성요소가 있는 주문을 시전할 수 없으며, [천둥](../core-rules/damage-types/thunder.md) 피해에 면역이다. |
| 노래 | • 하피가 마법의 선율로 주변 크리처를 [유인](luring-song-condition.md)한다.<br>• 하피가 행동 불능이 되거나 집중을 잃으면 노래가 끝난다. |
