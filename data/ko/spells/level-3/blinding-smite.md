---
id: blinding-smite
title_en: Blinding Smite
title_ko: 실명의 강타
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Blinding_Smite
source_revision: 405735
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Constitution saving throws
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Radiant damage
- Bugs
uids:
- Target_Smite_Blinding
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 3 Spell Slot
  'Damage: 3~24': Normal weapon damage + 3d8 Radiant
  Details:
  - Melee Weapon Attack Roll
  - 'CON Save (On Save: Target takes full damage but isn''t blinded)'
  - 'Range: Normal weapon range'
---

# 실명의 강타 (Blinding Smite)

**실명의 강타**는 [3레벨 방출술 주문](../spells.md)이다. [팔라딘](../../classes/paladin.md)이 [주문 슬롯](../spells.md)을 소모해 근접 무기 공격으로 [광휘](../../core-rules/damage-types/radiant.md) 피해를 추가로 주고 대상을 실명시킬 수도 있게 해 준다.

## 설명

천상의 섬광을 일으켜 대상을 [실명](https://bg3.wiki/wiki/Blinded_(Blinding_Smite))시킬 수 있습니다

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **피해: 3~24**: 일반 무기 피해+ 3d8 [광휘](../../core-rules/damage-types/radiant.md)
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 피해를 전부 받지만 실명되지 않는다)
  - 사거리: 일반 무기 사거리

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Target_Smite_Blinding`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 실명 (실명의 강타)

**[실명](https://bg3.wiki/wiki/Blinded_(Blinding_Smite))**

지속 시간: 10턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향받은 크리처는 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 영향받은 크리처의 원거리 공격과 주문은 사거리가 3 m (10 ft)가 된다.
- 영향받은 크리처에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 얻는다.
- 각 턴이 끝날 때 영향받은 크리처는 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)을 한다. 성공하면 상태가 해제된다.

## 습득 방법

클래스:

- 클래스 레벨 9: [팔라딘](../../classes/paladin.md)

## 비고

- 추가 작동 방식에 관한 정보는 [강타](../other/smite.md)를 참고.

## 버그

- 명예 모드에서는 코드의 오버라이드 때문에 이 행동의 모든 [주문 슬롯](../spells.md) 버전이 공격 애니메이션을 바꾼다.
