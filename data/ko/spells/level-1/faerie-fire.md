---
id: faerie-fire
title_en: Faerie Fire
title_ko: 요정불
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Faerie_Fire
source_revision: 418366
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Dexterity saving throws
- Actions
uids:
- Target_FaerieFire
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - Concentration
---

# 요정불 (Faerie Fire)

> 참고: [드로우 마법: 요정불](https://bg3.wiki/wiki/Drow_Magic:_Faerie_Fire)

**요정불**은 [1레벨 방출술 주문](../spells.md)이다. 주문시전자가 찬란한 빛을 불러낼 수 있게 해 준다. 반경 안에 들어온 크리처는 일시적으로 희미한 빛을 내며 [투명](../../conditions/invisible.md) 상태가 될 수 없다.

## 설명

빛 안의 모든 대상이 눈에 보이게 되며, 대상에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 18 m (60 ft)
  - 효과 범위: 반경 6 m (20 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_FaerieFire`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 요정불

**[요정불](../../conditions/faerie-fire-condition.md)**

지속 시간: 10턴

- 희미한 빛을 낸다. 받는 공격은 [이점](../../core-rules/advantage.md)을 얻는다. [투명](../../core-rules/conditions.md) 상태가 될 수 없다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [드루이드](../../classes/druid.md), [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문), [대요정](../../classes/subclasses/the-archfey.md)
- 클래스 레벨 3: [무리지기](../../classes/subclasses/swarmkeeper.md)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md), [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)

## 비고

- [드로우](../../races/drow.md)와 [드로우 하프엘프](../../races/half-elf.md) 캐릭터는 3레벨에 고유 변형인 [드로우 마법: 요정불](https://bg3.wiki/wiki/Drow_Magic:_Faerie_Fire)을 얻는다. 이 주문은 [긴 휴식](../../core-rules/resting.md)마다 한 번 시전할 수 있고 주문 슬롯을 소모하지 않는다.

## 관련 아이템

- [헬라이더 장궁](../../equipment/weapons/hellrider-longbow.md) - 이 무기로 피해를 줄 때 [난이도](../../core-rules/dice-rolls.md) 12 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)으로 [요정불](../../conditions/faerie-fire-condition.md)을 건다.
- [시아나이드](../../equipment/weapons/xyanyde.md) - 짧은 휴식마다 한 번, 이 무기의 공격이 빗나가면 [요정불](../../conditions/faerie-fire-condition.md)을 건다.
- [사냥의 머리띠](../../equipment/headwear/circlet-of-hunting.md) - [요정불](../../conditions/faerie-fire-condition.md)로 표시된 크리처에 대한 명중 굴림에 +1d4 보너스를 얻는다.
