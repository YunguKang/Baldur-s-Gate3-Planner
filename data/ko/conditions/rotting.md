---
id: rotting
title_en: Rotting
title_ko: 부패
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Rotting
source_revision: 447759
source_lastmod: '2026-11-28T13:54:21Z'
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
- Constitution saving throws
uids:
- HAG_ROT
- HAG_ROT
---

# 부패 (Rotting)

**부패**

- 벌어진 상처가 썩기 시작한다.
- 매력을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 상태의 지속 시간이 끝날 때 [난이도](../core-rules/dice-rolls.md) 15 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하면 상태가 제거된다. 실패하면 [살점 부패](flesh-rot.md) 상태가 된다.

[질병](technical/diseased-status-group.md)

## 기술 정보

UID

`HAG_ROT`

[중첩 ID](../core-rules/conditions.md): `HAG_ROT`

[상태 그룹](../core-rules/status-groups.md): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## 상태: 살점 부패

**[살점 부패](flesh-rot.md)**

지속 시간: 25턴

[건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md) ([난이도](../core-rules/dice-rolls.md) 15)

- 살점이 썩어 가고 있다.
- 매력을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 모든 피해에 [취약](../core-rules/damage.md)해진다.
- 지속 시간이 끝날 때 [난이도](../core-rules/dice-rolls.md) 15 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하면 상태가 제거되고, 그렇지 않으면 다시 적용된다.

## 비고

- [하급 회복](../spells/level-2/lesser-restoration.md), [치유의 손길](../features/actions/lay-on-hands.md), [활력의 물약](../items/consumables/potion-of-vitality.md)처럼 [질병](https://bg3.wiki/wiki/Diseased)을 치료하는 수단으로 일찍 끝낼 수 있다.

## 부패의 출처

- [벌어진 상처](open-wound.md)
