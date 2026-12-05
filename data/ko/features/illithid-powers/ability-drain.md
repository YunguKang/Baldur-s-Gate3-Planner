---
id: ability-drain
title_en: Ability Drain
title_ko: 능력치 흡수
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Ability_Drain
source_revision: 432037
source_lastmod: '2026-11-28T13:23:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
- Illithid Powers
uids:
- TAD_DrainAbility
properties:
  _: 'Recharge: Per turn'
---

# 능력치 흡수 (Ability Drain)

**능력치 흡수**는 지속 효과 특성이자 [일리시드 능력](https://bg3.wiki/wiki/Illithid_Power)이다. 공격할 때 턴당 1회, 대상의 해당 [능력치](../../core-rules/abilities.md)를 1 낮춘다.

## 설명

턴당 1회, [명중 굴림](../../core-rules/attacks.md)을 하면 그 공격이 대상의 해당 [능력치](../../core-rules/abilities.md)를 1 낮춥니다. 낮아진 능력치는 1 밑으로 내려가지 않습니다.

낮아지는 능력치는 명중 굴림에 사용한 능력치와 같습니다.

근접 무기는 대개 [근력](../../core-rules/abilities/strength.md), 원거리 무기는 대개 [민첩](../../core-rules/abilities/dexterity.md), 주문은 대개 당신의 [주문 시전 능력치](https://bg3.wiki/wiki/Spellcasting_Ability)입니다.

능력치 흡수의 영향을 받은 대상은 전투가 끝나면 능력치를 되찾습니다.

## 속성

- **세부 정보**

- 재충전: 턴마다

## 기술 정보

UID

`TAD_DrainAbility`

속성 플래그: Highlighted, OncePerTurn

스탯 펑터 컨텍스트: `OnAttack`

## 상태: 능력치 흡수: 근력

**[능력치 흡수: 근력](../../conditions/ability-drain-strength.md)**

지속 시간: 1턴

- 능력치 흡수로 근력이 낮아졌다.

## 상태: 능력치 흡수: 민첩

**[능력치 흡수: 민첩](../../conditions/ability-drain-dexterity.md)**

지속 시간: 1턴

- 능력치 흡수로 민첩이 낮아졌다

## 상태: 능력치 흡수: 지능

**[능력치 흡수: 지능](../../conditions/ability-drain-intelligence.md)**

지속 시간: 1턴

- 능력치 흡수로 지능이 낮아졌다.

## 상태: 능력치 흡수: 지혜

**[능력치 흡수: 지혜](../../conditions/ability-drain-wisdom.md)**

지속 시간: 1턴

- 능력치 흡수로 지혜가 낮아졌다.

## 상태: 능력치 흡수: 매력

**[능력치 흡수: 매력](../../conditions/ability-drain-charisma.md)**

지속 시간: 1턴

- 능력치 흡수로 매력이 낮아졌다.

## 습득 방법

사용하는 크리처:

- [완전한 일리시드](../../races/full-illithid.md), [오르페우스](../../creatures/orpheus.md)

다른 습득 방법:

- 다음을 얻은 뒤 [마인드 플레이어 기생충 표본](../../items/consumables/mind-flayer-parasite-specimen.md)으로 [일리시드 능력](illithid-powers.md) 기술 트리에서 해금:
  - [초능력 과부하](psionic-overload.md)
- 완전한 일리시드가 되면 자동으로 획득

## 비고

- [주문 시전 능력치](../../spells/spells.md)를 쓰는 무기 공격(예: [실레일리](../../spells/level-0/shillelagh.md), [계약 무기 결속](../actions/bind-pact-weapon.md)을 통하거나, 단순히 [숲의 시미터](../../equipment/weapons/sylvan-scimitar.md)나 [지옥의 레이피어](../../equipment/weapons/infernal-rapier.md)를 쓰는 경우)은 해당 주문 시전 능력치에 능력치 흡수를 적용한다.
- 크리처가 [의식 불명](../../conditions/technical/unconscious-status-group.md), [행동 불능](../../conditions/technical/incapacitated-status-group.md), [석화](../../conditions/technical/petrified-status-group.md) 상태 그룹의 상태를 받으면 모든 능력치 흡수 상태가 해제된다.
- 능력치 흡수는 아군을 대상으로 한 공격에는 발동하지 않는다.
- 핫픽스 #16부터 능력치 흡수는 대상의 능력치를 1 밑으로 낮추지 않는다.
  - 크리처의 총 능력치(다른 모든 증가와 감소 포함)가 1 이하이면, 그 크리처에 대한 공격은 능력치 흡수를 발동시키지 않는다.
