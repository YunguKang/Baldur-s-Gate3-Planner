---
id: heat-metal-reapply-damage
title_en: 'Heat Metal: Reapply Damage'
title_ko: '금속 가열: 피해 재적용'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Heat_Metal:_Reapply_Damage
source_revision: 428671
source_lastmod: '2026-11-28T13:26:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Bonus actions
- Sources of Fire damage
- Bugs
uids:
- Target_HeatMetal_Reapply
properties:
  Cost: Bonus Action
  'Damage: 2~16': 2d8 Fire
  Details:
  - 'CON Save (Spell save DC) (On Save: Target takes full damage, but suffers Disadvantage on attack rolls instead of being disarmed)'
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 금속 가열: 피해 재적용 (Heat Metal: Reapply Damage)

**금속 가열: 피해 재적용**은 [2레벨 변환술 주문](../spells.md)이다. 주문시전자가 대상에게 [금속 가열](heat-metal.md)의 효과를 다시 적용할 수 있게 해 준다.

## 설명

달궈진 금속이 화염으로 고동치게 하여, 그 금속에 닿아 있는 크리처가 그것을 떨어뜨리거나 [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받게 합니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **피해: 2~16**: 2d8 [화염](../../core-rules/damage-types/fire.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 피해를 전부 받지만, 무장 해제되는 대신 명중 굴림에 [불리점](../../core-rules/advantage.md)을 받는다)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): [금속 가열](heat-metal.md)을 더 높은 레벨로 시전하면, 재적용할 때 2레벨을 넘는 주문 슬롯 레벨마다 [화염](../../core-rules/damage-types/fire.md) 피해를 1d8 추가로 준다.

## 기술 정보

UID

`Target_HeatMetal_Reapply`

주문 플래그

[IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## 상태: 무기 떨어뜨림!

**[무기 떨어뜨림!](https://bg3.wiki/wiki/Weapon_Dropped!)**

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 적 때문에 무기를 땅에 떨어뜨렸다.

## 상태: 금속 가열: 불리점

**[금속 가열: 불리점](https://bg3.wiki/wiki/Heat_Metal:_Disadvantage)**

지속 시간: 1턴

- 시전자의 다음 턴이 시작될 때까지 [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

그 밖의 습득 방법:

- 대상에게 [금속 가열](heat-metal.md)을 시전한 다음 턴에, 집중을 유지하고 있는 한 부여된다.

## 버그

- khn 스크립트 오류 때문에 금속 가열: 재적용은 적이 무기를 떨어뜨리게 하는 일이 *절대* 없고 항상 불리점을 부여한다.
