---
id: hunger-of-hadar
title_en: Hunger of Hadar
title_ko: 하다르의 굶주림
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Hunger_of_Hadar
source_revision: 414550
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Dexterity saving throws
- Actions
- Sources of Cold damage
- Sources of Acid damage
- Bugs
uids:
- Target_HungerOfHadar
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 4~24': 2d6 Cold + 2d6 Acid (Dexterity Saving Throw to negate)
  Details:
  - DEX Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Hunger of Hadar'
  - Concentration
  - 'Duration: 10 turns'
---

# 하다르의 굶주림 (Hunger of Hadar)

**하다르의 굶주림**은 [3레벨 소환술 주문](../spells.md)이다. 안에 있는 크리처에게 피해를 주고 이동 속도 감소를 비롯한 상태를 부여하는 범위를 만든다.

## 설명

이 검은 구체 안의 크리처는 [실명](../../conditions/blinded.md) 상태가 되고, 자기 턴이 끝날 때와 시작할 때 피해를 받는다.

범위 안에서 턴을 시작하는 크리처는 2d6 [냉기](../../core-rules/damage-types/cold.md) 피해를 받는다. 범위 안에서 턴을 끝내는 크리처는 2d6 [산성](../../core-rules/damage-types/acid.md) 피해를 받을 수 있다.

이 범위는 [험지](../../conditions/difficult-terrain.md)다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **피해: 4~24**: 2d6 [냉기](../../core-rules/damage-types/cold.md)+ 2d6 [산성](../../core-rules/damage-types/acid.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 무효)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 18 m (60 ft)
  - 효과 범위: 반경 6 m (20 ft)
  - 범위 생성: 하다르의 굶주림
  - [집중](../../core-rules/concentration.md)
  - 지속 시간: 10턴

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_HungerOfHadar`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 하다르의 굶주림

**[하다르의 굶주림](https://bg3.wiki/wiki/Hunger_of_Hadar_(area))**지속 시간: 10턴 효과 범위: 반경 6 m (20 ft) 미지의 공포가 들끓는 차가운 암흑의 구체. 범위 안에서 턴을 시작하는 크리처는 2d6 [냉기](../../core-rules/damage-types/cold.md) 피해를 받는다. 범위 안에서 턴을 끝내는 크리처는 2d6 [산성](../../core-rules/damage-types/acid.md) 피해를 받을 수 있다.이 범위는 험지이며 안에 있는 크리처는 [실명](../../conditions/blinded.md) 상태가 된다. 유형: [소환됨](../../core-rules/areas.md) 상태: 하다르의 굶주림 (오라) **[하다르의 굶주림](https://bg3.wiki/wiki/Hunger_of_Hadar_(aura))** • 미지의 공포가 들끓는 차가운 암흑의 구체.<br>• 범위 안에서 턴을 시작하는 크리처는 2d6 [냉기](../../core-rules/damage-types/cold.md) 피해를 받는다. 범위 안에서 턴을 끝내는 크리처는 2d6 [산성](../../core-rules/damage-types/acid.md) 피해를 받을 수 있다.<br>• 이 범위는 [험지](../../conditions/difficult-terrain.md)이며, 안에 있는 크리처는 [실명](../../conditions/blinded.md) 상태가 된다.

## 습득 방법

클래스:

- 클래스 레벨 5: [워락](../../classes/warlock.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

## 비고

- 이 주문의 냉기 피해는 시전자가 아니라 만들어진 환경이 주는 것으로 보인다. 그래서 [겨울의 손아귀](https://bg3.wiki/wiki/Winter's_Clutches)의 [서리로 뒤덮임](../../conditions/encrusted-with-frost.md) 효과를 발동시키지 않는다.
- 하다르의 굶주림의 주문 영창은 **Ira Et Dolor**로, 라틴어로 *"분노와 고통"*이라는 뜻이다.

## 버그

- 이 주문은 시전자의 주문 내성 난이도 대신 고정된 난이도 12 주문 내성 굴림을 잘못 사용한다. 다만 주문의 나머지 효과에는 내성 굴림이 필요 없으므로 2d6 [산성](../../core-rules/damage-types/acid.md) 피해에만 영향을 준다.
- [4레벨 주문 슬롯](../spells.md)으로 상위 시전하면, 적에게 시전할 때 효과음이 재생되지 않는다.
