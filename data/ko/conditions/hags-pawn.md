---
id: hags-pawn
title_en: Hag's Pawn
title_ko: 해그의 졸
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hag's_Pawn
source_revision: 446820
source_lastmod: '2026-11-28T13:55:44Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions
uids:
- HAG_MASK_CONTROLLED
- HAG_MASK_CONTROLLED_NPC
- HAG_MASK_CONTROLLED
---

# 해그의 졸 (Hag's Pawn)

**해그의 졸**

- 에델이 조종하고 있다. 가면을 벗기거나 주문시전자가 죽을 때까지 상태가 지속된다.

## 기술 정보

UIDs

`HAG_MASK_CONTROLLED`

`HAG_MASK_CONTROLLED_NPC`

[중첩 ID](../core-rules/conditions.md): `HAG_MASK_CONTROLLED`

[상태 그룹](../core-rules/status-groups.md): [SG_Possessed](https://bg3.wiki/wiki/SG_Possessed), [SG_ScriptedPeaceBehaviour](technical/sg-scriptedpeacebehaviour.md)

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, 예상치 못한 방식으로 행동할 수 있다.
- 툴팁 설명에는 가면을 벗기거나 죽을 때까지 지속된다고 되어 있지만, 턴마다 [난이도](../core-rules/dice-rolls.md) 19 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하면 이 상태를 억누를 수 있다

## 해그의 졸의 출처

- [덧없는 속삭임](ephemeral-whispers.md)
