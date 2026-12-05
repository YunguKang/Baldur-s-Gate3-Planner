---
id: elemental-infusion
title_en: Elemental Infusion
title_ko: 원소 주입
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Elemental_Infusion
source_revision: 432497
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_ElementalGish_ElementalInfusion_Ring_Passive
---

# 원소 주입 (Elemental Infusion)

**원소 주입**은 주문으로 원소 피해를 준 뒤 착용자의 다음 무기 공격에 원소 피해를 더하는 지속 효과 특성이다.

## 설명

[주문](../../spells/spells.md)이나 [소마법](../../spells/lists/list-of-cantrips.md)으로 [산성](../../core-rules/damage-types/acid.md), [냉기](../../core-rules/damage-types/cold.md), [화염](../../core-rules/damage-types/fire.md), [번개](../../core-rules/damage-types/lightning.md), [천둥](../../core-rules/damage-types/thunder.md) 피해를 주면 그 원소가 무기에 주입된다.

다음 턴이 끝날 때까지, 처음 성공한 무기 공격에 그 원소의 피해를 **1d4** 추가로 준다.

## 기술 정보

UID

`MAG_ElementalGish_ElementalInfusion_Ring_Passive`

스탯 펑터 컨텍스트: `OnDamage`

## 습득 방법

부여하는 장비:

- [원소 주입의 반지](../../equipment/rings/ring-of-elemental-infusion.md)

사용하는 크리처:

- [움라악](../../creatures/umraac.md)

## 비고

- 원소 주입은 한 번의 무기 공격에 피해 보너스를 [여러 번](../../core-rules/damage-mechanics.md) 적용할 수 있다.
- 각 원소 피해 강화 상태는 모두 같은 `StackID`를 공유하므로, 한 캐릭터에게 한 번에 하나만 활성화될 수 있다. 그런데 이 상태들은 `StackType`으로 `Overwrite`도 사용하므로, 지속 효과가 마지막으로 적용한 상태가 착용자의 다음 무기 공격에 실제로 영향을 주는 상태가 된다. 지속 효과가 작성된 방식 때문에 상태들이 다음 우선순위를 따르는 우선순위 효과가 생긴다(뒤의 상태가 앞의 상태를 덮어쓴다).
  - [산성 주입](../../conditions/acid-infusion.md) < [냉기 주입](../../conditions/cold-infusion.md) < [화염 주입](../../conditions/fire-infusion.md) < [번개 주입](../../conditions/lightning-infusion.md) < [천둥 주입](../../conditions/thunder-infusion.md)
    - 즉 캐릭터가 주로 화염 피해를 주는 주문으로 적을 공격하면서 천둥 추가 피해도 주고 있다면, 캐릭터에게는 천둥 주입이 남는다.

## 상태: 산성 주입

**[산성 주입](../../conditions/acid-infusion.md)**

지속 시간: 2턴

- 영향을 받은 개체는 다음에 무기로 피해를 줄 때 1d4 [산성](../../core-rules/damage-types/acid.md) 피해를 추가로 준다.

## 상태: 냉기 주입

**[냉기 주입](../../conditions/cold-infusion.md)**

지속 시간: 2턴

- 영향을 받은 개체는 다음에 무기로 피해를 줄 때 1d4 [냉기](../../core-rules/damage-types/cold.md) 피해를 추가로 준다.

## 상태: 화염 주입

**[화염 주입](../../conditions/fire-infusion.md)**

지속 시간: 2턴

- 영향을 받은 개체는 다음에 무기로 피해를 줄 때 1d4 [화염](../../core-rules/damage-types/fire.md) 피해를 추가로 준다.

## 상태: 번개 주입

**[번개 주입](../../conditions/lightning-infusion.md)**

지속 시간: 2턴

- 영향을 받은 개체는 다음에 무기로 피해를 줄 때 1d4 [번개](../../core-rules/damage-types/lightning.md) 피해를 추가로 준다.

## 상태: 천둥 주입

**[천둥 주입](../../conditions/thunder-infusion.md)**

지속 시간: 2턴

- 영향을 받은 개체는 다음에 무기로 피해를 줄 때 1d4 [천둥](../../core-rules/damage-types/thunder.md) 피해를 추가로 준다.
