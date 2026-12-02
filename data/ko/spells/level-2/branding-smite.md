---
id: branding-smite
title_en: Branding Smite
title_ko: 낙인의 강타
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Branding_Smite
source_revision: 416734
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Bonus actions
- Sources of Radiant damage
- Bugs
- Light Emitting
uids:
- Target_Smite_Branding_Container
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 2 Spell Slot
  'Damage: 2~12': Normal weapon damage + 2d6 Radiant
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# 낙인의 강타 (Branding Smite)

> 참고: [아베르누스의 유산: 낙인의 강타](https://bg3.wiki/wiki/Legacy_of_Avernus:_Branding_Smite)

**낙인의 강타**는 [2레벨 방출술 주문](../spells.md)이다. 주문시전자의 무기가 아스트랄의 광채로 빛나며, 대상에게 빛으로 표식을 남겨 [투명](../../conditions/invisible.md) 상태가 되지 못하게 할 수 있다.

## 설명

공격할 때 무기가 아스트랄의 광채로 빛나며, 대상에게 빛으로 표식을 남겨 [투명](../../conditions/invisible.md) 상태가 되지 못하게 할 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 2~12**: 일반 무기 피해+ 2d6 [광휘](../../core-rules/damage-types/radiant.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 일반 무기 사거리
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

레벨마다 1d6 [광휘](../../core-rules/damage-types/radiant.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_Smite_Branding_Container`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [낙인의 강타 (근접)](https://bg3.wiki/wiki/Branding_Smite_(Melee))
- [낙인의 강타 (원거리)](https://bg3.wiki/wiki/Branding_Smite_(Ranged))

## 상태: 낙인의 강타

**[낙인의 강타](https://bg3.wiki/wiki/Branding_Smite_(condition))**

지속 시간: 10턴

- [투명](../../core-rules/conditions.md) 상태가 될 수 없다.

## 습득 방법

클래스:

- 클래스 레벨 3: [헥스블레이드](../../classes/subclasses/the-hexblade.md)
- 클래스 레벨 5: [팔라딘](../../classes/paladin.md)

## 비고

- 추가 기능 정보는 [강타](../other/smite.md) 참조.
- 이 주문은 다른 대부분의 강타 주문과 달리 원거리 무기로도 쓸 수 있다.
- [자리엘 티플링](../../races/tiefling.md)은 [아베르누스의 유산: 낙인의 강타](https://bg3.wiki/wiki/Legacy_of_Avernus:_Branding_Smite)라는 특수 버전을 얻는다. [긴 휴식](../../core-rules/resting.md)마다 한 번만 시전할 수 있지만 명중 시 주문 슬롯을 소모하지 않는다.
- 이 주문은 [낙인의 강타 (근접)](https://bg3.wiki/wiki/Branding_Smite_(Melee))과 달리 1 m (3 ft)의 작은 반경을 가진다. 이 반경 안에서 지면을 대상으로 삼아도 대상 하나에게 피해를 주고 [낙인의 강타](https://bg3.wiki/wiki/Branding_Smite_(condition))를 적용할 수 있으며, 그 대상은 [투명](../../conditions/invisible.md) 상태여서 직접 대상으로 삼을 수 없는 것이어도 된다.

## 버그

- [4레벨 주문 슬롯](../spells.md)으로 시전한 낙인의 강타는 툴팁 피해가 이 주문의 [2레벨 주문 슬롯](../spells.md) 기준으로 잘못 표시된다.
- 낙인의 강타의 주문 보관함은 워락의 경우 현재 주문 슬롯 레벨을 올바르게 표시하지 않는다.
- 이 주문에는 아이템을 대상으로 삼는 것을 막는 제한이 없으며, 반경이 작고 대상 제한이 1이기 때문에 크리처를 대상으로 삼았는데도 반경 안의 아이템에 [낙인의 강타](https://bg3.wiki/wiki/Branding_Smite_(condition))가 적용될 수 있다.
