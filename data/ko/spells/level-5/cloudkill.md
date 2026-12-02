---
id: cloudkill
title_en: Cloudkill
title_ko: 죽음의 구름
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Cloudkill
source_revision: 411701
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Poison damage
- Bugs
- Recastable spells
uids:
- Target_Cloudkill
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 5~40': 5d8 Poison (Constitution Saving Throw to halve)
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Cloudkill'
  - Concentration
---

# 죽음의 구름 (Cloudkill)

**죽음의 구름**은 [5레벨 소환술 주문](../spells.md)이다. 감싼 모든 것에 피해를 주고 시야를 가리는, 옮길 수 있는 구름을 만들어 낸다.

## 설명

턴마다 5d8 [독](../../core-rules/damage-types/poison.md) 피해를 주는 큰 구름을 만든다. 매 턴 구름의 위치를 옮길 수 있다.

구름은 그 안의 모든 것을 심하게 가린다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **피해: 5~40**: 5d8 [독](../../core-rules/damage-types/poison.md) ([건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 절반)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 범위 생성: 죽음의 구름
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 5레벨을 넘는 주문 슬롯 레벨마다 1d8 [독](../../core-rules/damage-types/poison.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_Cloudkill`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 범위: 죽음의 구름

**[죽음의 구름](https://bg3.wiki/wiki/Cloudkill_(cloud))**지속 시간: 10턴 효과 범위: 반경 6 m (20 ft) 구름 안에 머무는 크리처는 큰 독 피해를 받는다. 구름은 그 안에 있는 것을 심하게 가리기도 한다. 유형: [구름](../../core-rules/areas.md) 상태: 죽음의 구름 **[죽음의 구름](https://bg3.wiki/wiki/Cloudkill_(condition))**지속 시간: 지면 효과 위에 있는 동안 • 구름 안에 머무는 동안, 영향을 받는 개체는 매 턴 5d8 [독](../../core-rules/damage-types/poison.md) 피해를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 9: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (늪, 언더다크), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [5레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [죽음의 구름 두루마리](https://bg3.wiki/wiki/Scroll_of_Cloudkill)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- [완전히 배부름](../../conditions/thoroughly-stuffed.md), [독 저항](https://bg3.wiki/wiki/Poison_Resistance), [자연의 수호](../../features/passive/natures-ward.md), [신체의 순수](../../features/passive/purity-of-body.md)의 효과를 받는 캐릭터는 이 주문의 피해에 면역이다.
- **죽음의 구름**은 [집중](../../core-rules/concentration.md)이 깨지지 않는 한 주문 슬롯을 더 쓰지 않고 다시 시전할 수 있으며, 사실상 구름 범위를 '옮기는' 셈이다. 이 재시전은 *부여된* 주문으로 취급되어, 죽음의 구름을 처음 시전할 때 쓴 수정치가 아니라 가장 최근에 얻은 주문 시전 클래스의 주문 시전 수정치를 사용한다. 이 때문에 주문 내성 난이도가 예상보다 낮아질 수 있다.
- 재시전할 때 죽음의 구름의 사거리는 9 m (30 ft)로 더 짧다.

## 버그

- 6레벨로 상위 시전하면, 지면 효과에 연결된 입자 효과가 없어서 죽음의 구름이 보이지 않는 구름을 만든다.
  - 이 구름의 지면 효과 ID가 캐릭터 `PathInfluence`에 빠져 있어서 NPC는 이 구름에서 자동으로 벗어나지 않는다.
- 구름은 처음 시전한 시점이 아니라 마지막으로 재시전한 시점부터 10턴 동안 지속된다. 이 때문에 시전자가 더는 죽음의 구름을 재시전할 수 없는데도 집중 효과와 구름이 예상보다 오래 남는 상황이 자주 생긴다.
