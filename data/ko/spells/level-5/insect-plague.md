---
id: insect-plague
title_en: Insect Plague
title_ko: 곤충 떼
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Insect_Plague
source_revision: 429848
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Actions
- Sources of Piercing damage
- Bugs
uids:
- Target_InsectPlague
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 4~40': 4d10 Piercing
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Insect Plague'
  - Concentration
---

# 곤충 떼 (Insect Plague)

> 이 문서는 주문에 관한 것이다. 다른 용법은 [곤충 떼 (동음이의)](https://bg3.wiki/wiki/Insect_Plague_(disambiguation)) 문서를 참고.

**곤충 떼**는 [5레벨 소환술 주문](../spells.md)이다. 주문시전자는 전장의 일부에 피해를 주고 적을 약화시키는 곤충 무리를 만들어 낼 수 있다.

## 설명

메뚜기 떼가 범위 내의 모두를 공격하고, 그 범위를 [험지](../../conditions/difficult-terrain.md)로 만들며, [포착](../../core-rules/skills/perception.md) [판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 부여합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **피해: 4~40**: 4d10 [관통](../../core-rules/damage-types/piercing.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 6 m (20 ft) 반경
  - 범위 생성: 곤충 떼
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 5레벨을 넘는 주문 슬롯 레벨마다 1d10 [관통](../../core-rules/damage-types/piercing.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_InsectPlague`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 곤충 떼

**[곤충 떼](https://bg3.wiki/wiki/Insect_Plague_(area))**지속 시간: 10턴효과 범위: 6 m (20 ft) 반경 떼 지어 물어뜯는 메뚜기가 허공을 가득 메운다. 턴마다 4d10 [관통](../../core-rules/damage-types/piercing.md) 피해를 주고, 그 범위를 [험지](../../conditions/difficult-terrain.md)로 만들며, 포착 [판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 부여한다. 유형: [소환됨](../../core-rules/areas.md) 상태: 곤충 떼 (오라) **[곤충 떼](https://bg3.wiki/wiki/Insect_Plague_(aura))** • 떼 지어 물어뜯는 메뚜기가 허공을 가득 메운다. 턴마다 4d10 [관통](../../core-rules/damage-types/piercing.md) 피해를 주고, 그 범위를 [험지](../../conditions/difficult-terrain.md)로 만들며, 포착 [판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 부여한다.

## 습득 방법

클래스:

- 클래스 레벨 9: [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [자연 권역](../../classes/subclasses/nature-domain.md) (권역 주문), [폭풍 권역](../../classes/subclasses/tempest-domain.md) (권역 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (사막/초원/늪)

## 버그

- 이 주문은 [독](../../core-rules/damage-types/poison.md) 피해를 전혀 주지 않는데도 독 `DamageType`으로 태그되어 있다.
- 적에게 처음 시전하면, 전투 기록에는 그 적이 내성 굴림을 따로 두 번 하는 것으로 표시된다.
- 최초 시전 이후의 턴에서는 곤충 떼가 [난이도](../../core-rules/dice-rolls.md)를 정할 때 [주문 시전 수정치](../spells.md)가 아니라 시전자의 [건강](../../core-rules/abilities/constitution.md) 수정치를 사용한다.
- [6레벨 주문 슬롯](../spells.md)으로 상위 시전하면, 크리처가 반경에 처음 들어올 때 원래 적용되는 기술적 상태가 곤충 떼에 빠져 있다. 이 때문에 [5레벨 주문 슬롯](../spells.md)으로 시전했을 때와 다른 다음과 같은 동작이 나타난다.
  - 같은 턴에 크리처가 반경에 처음 들어올 때와 반경 안에서 턴을 마칠 때 모두 피해를 받는다.
  - 한 턴 동안 크리처가 반경을 나갔다가 다시 들어올 때마다 피해를 받는다.
