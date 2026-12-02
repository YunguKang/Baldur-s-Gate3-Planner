---
id: hellish-rebuke
title_en: Hellish Rebuke
title_ko: 지옥의 질책
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hellish_Rebuke
source_revision: 446560
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Reactions
- Sources of Fire damage
- Bugs
uids:
- Target_HellishRebuke
- Interrupt_HellishRebuke
properties:
  Cost: Reaction + Level 1 Spell Slot
  'Damage: 2~20': 2d10 Fire (Dexterity Saving Throw to halve)
---

# 지옥의 질책 (Hellish Rebuke)

> 참고: [지옥의 유산: 지옥의 질책](https://bg3.wiki/wiki/Infernal_Legacy:_Hellish_Rebuke)

**지옥의 질책**은 [1레벨 방출술 주문](../spells.md)이다. 주문시전자가 크리처에게 피해를 받았을 때 [반응](../../core-rules/resources.md)으로 그 크리처를 [화염](../../core-rules/damage-types/fire.md) 피해를 주는 지옥불로 휩쌀 수 있게 해 준다.

## 설명

다음에 자신을 공격하는 자에게 불길로 반응하여 2d10 [화염](../../core-rules/damage-types/fire.md) 피해를 줍니다.

내성 굴림에 성공해도 대상은 절반의 피해를 받습니다.

## 속성

- **비용**: [반응](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 2~20**: 2d10 [화염](../../core-rules/damage-types/fire.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 절반)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 레벨당 1d10 [화염](../../core-rules/damage-types/fire.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_HellishRebuke`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 반응: 지옥의 질책

지옥의 질책 (반응 + 1레벨 주문 슬롯)

다음에 자신을 공격하는 자에게 불길로 반응하여 2d10 [화염](../../core-rules/damage-types/fire.md) 피해를 줍니다.

- 묻기
- UID `Interrupt_HellishRebuke`

## 습득 방법

클래스:

- 클래스 레벨 1: [워락](../../classes/warlock.md)
- 클래스 레벨 3: [맹세파기자](../../classes/subclasses/oathbreaker.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

재주로 부여: [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md)

사용하는 크리처: [화염 미르미돈](../../creatures/fire-myrmidon.md), [야생 변신: 화염 미르미돈](../../features/actions/wild-shape-fire-myrmidon.md)

## 비고

- [아스모데우스 티플링](../../races/tiefling.md)은 고유 변형인 [지옥의 유산: 지옥의 질책](https://bg3.wiki/wiki/Infernal_Legacy:_Hellish_Rebuke)을 받는다. [긴 휴식](../../core-rules/resting.md)마다 한 번 2레벨에 해당하는 위력으로 시전할 수 있으며 주문 슬롯을 소모하지 않는다.
- 바바리안은 [격노](../../features/actions/rage.md) 중에도 이 주문을 시전할 수 있다.
- 지옥의 질책을 워락 주문으로 배웠지만 일반(워락이 아닌) 주문 슬롯도 가진 캐릭터는 워락 주문 슬롯 대신 일반 주문 슬롯을 쓸 수 있다.

## 버그

- 주문 슬롯 레벨 5나 6으로 상위 시전하면 지옥의 질책의 피해가 [회피 기동](../../features/passive/evasion.md)으로 감소하지만, 더 낮은 레벨 버전은 그렇지 않다.
- 상위 시전 시 지옥의 질책의 표시와 관련된 버그가 여럿 있다.
  - 주문 슬롯 레벨 3이나 4로 상위 시전하면, 지옥의 질책의 *피해 툴팁*에는 2d10 [화염](../../core-rules/damage-types/fire.md) 피해만 준다고 표시된다. 실제로 입히는 피해는 사용한 주문 슬롯 레벨에 맞는 올바른 값이다.
  - 주문 슬롯 레벨 5나 6으로 상위 시전하면, 지옥의 질책의 *설명*에는 2d10 [화염](../../core-rules/damage-types/fire.md) 피해만 준다고 표시된다. 실제로 입히는 피해는 사용한 주문 슬롯 레벨에 맞는 올바른 값이다.
