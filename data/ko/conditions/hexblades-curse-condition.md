---
id: hexblades-curse-condition
title_en: Hexblade's Curse (condition)
title_ko: 헥스블레이드의 저주 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hexblade's_Curse_(condition)
source_revision: 446848
source_lastmod: '2026-11-28T13:57:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Bugs
- Conditions
uids:
- HEXBLADES_CURSE
---

# 헥스블레이드의 저주 (상태) (Hexblade's Curse (condition))

**헥스블레이드의 저주**

- 헥스블레이드 워락에게 저주받았다. 이 개체를 저주한 워락은 이 개체에 대한 피해 굴림에 자신의 [숙련 보너스](../core-rules/proficiency.md)를 더한다. 또한 이 개체를 공격할 때 [치명타](../core-rules/critical-hit.md)를 내는 데 필요한 [굴림](../core-rules/attacks.md) 값이 1 줄어든다.

## 기술 정보

UID

`HEXBLADES_CURSE`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 버그

- 헥스블레이드의 저주에는 `OnAttack`에 대한 `BoostContext` 검사가 포함되어 있다. 이에 대응하는 `BoostConditions` 검사는 없지만, 이 때문에 워락이 첫 공격을 하기 전까지 이 상태의 효과가 작동하지 않는다. 워락이 이미 적에게 헥스블레이드의 저주를 걸어 둔 세이브 파일을 다시 불러온 뒤에 가장 두드러진다.

## 헥스블레이드의 저주의 출처

- [주술 무기](hexed-weapon.md)
- [헥스블레이드의 저주](../features/actions/hexblades-curse.md)
