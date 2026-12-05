---
id: rage-wild-magic
title_en: 'Rage: Wild Magic'
title_ko: '격노: 야생 마법'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Rage:_Wild_Magic
source_revision: 439499
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Rage actions
- Bugs
uids:
- Shout_Rage_WildMagic
properties:
  Cost: Bonus Action + Rage Charge
  Details:
  - 'Range: Self'
  - 'Duration: 10 turns'
---

# 격노: 야생 마법 (Rage: Wild Magic)

> 이 문서는 격노 행동의 야생 마법 버전을 다룬다. 다른 뜻은 [격노 (동음이의)](../../disambiguation/rage-disambiguation.md) 문서를 참고.

**격노: 야생 마법**은 [야생 마법](../../classes/subclasses/wild-magic-barbarian-subclass.md) 바바리안의 추가 행동이다. 일반 [격노](rage.md)를 대체하며, 격노에 들어갈 때 무작위 마법 효과를 일으킨다.

## 설명

[격노](../../conditions/rage-condition.md)에 들어가 내면에서 들끓는 마법을 모두 방출하여 무작위 마법 효과를 일으킨다.

물리 피해에 [저항](../../core-rules/resistances.md)을 얻고, 근력 [능력 판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

전투 중에만 사용할 수 있다.<br>매 턴 적을 공격하거나 피해를 받지 않으면 격노가 일찍 끝난다.<br>격노 중에는 주문을 시전하거나 주문에 집중할 수 없다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [격노 충전](../other/rage-charge.md)
- **세부 정보**
  - 사거리: 자신
  - 지속 시간: 10턴

## 마법 효과

| 효과 | 설명 |
|---|---|
| [빛줄기](wild-magic-bolt-of-light.md) | 매 턴 [추가 행동](../../core-rules/resources.md)으로 10 m (33 ft) 이내의 대상에게 가슴에서 빛줄기를 쏠 수 있다. 야생 마법: 빛줄기는 1d6의 [광휘](../../core-rules/damage-types/radiant.md) 피해를 주고, 대상이 [난이도](../../core-rules/dice-rolls.md) 12의 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 실패하면 1턴 동안 [실명](../../conditions/blinded.md)시킨다. |
| [어둠의 촉수](wild-magic-dark-tendrils.md) | 그림자 촉수가 자신에게서 바깥으로 뻗어 나가 후려친다. 9 m (30 ft) 이내의 각 크리처는 [난이도](../../core-rules/dice-rolls.md) 12의 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 1d12의 [사령](../../core-rules/damage-types/necrotic.md) 피해를 받는다. 또한 자신은 1d12의 [임시 생명력](../../core-rules/hit-points.md)을 얻는다. |
| [무형의 영혼](wild-magic-intangible-spirit.md) | 매 턴 [추가 행동](../../core-rules/resources.md)으로 10 m (33 ft) 이내에 유령 플럼프를 소환할 수 있다. 플럼프는 자신의 턴이 끝날 때 폭발하여, 4.5 m (15 ft) 이내에서 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 실패한 모두에게 1d6의 [역장](../../core-rules/damage-types/force.md) 피해를 준다. 난이도는 소환한 자의 건강 수정치를 기준으로 한다. |
| [마법 응징](wild-magic-magic-retribution.md) | 거칠고 복수심에 찬 마법이 자신을 보호한다. 자신을 명중시킨 적은 보복으로 1d6의 [역장](../../core-rules/damage-types/force.md) 피해를 받는다. |
| [보호의 빛](wild-magic-protective-lights.md) | 자신과 3 m (10 ft) 이내의 모든 아군이 [방어력](../../core-rules/armour-class.md)에 +1 보너스를 받는다. |
| [순간이동](wild-magic-teleport-barbarian.md) | 매 턴 [추가 행동](../../core-rules/resources.md)으로 18 m (60 ft) 이내의 보이는 빈 공간으로 순간이동할 수 있다 |
| [덩굴 성장](wild-magic-vine-growth.md) | 꽃과 덩굴이 자신에게서 반경 4.5 m (15 ft)로 퍼져 나가 자신을 제외한 모두에게 [험지](../../conditions/difficult-terrain.md)를 만든다. |
| [무기 주입](wild-magic-weapon-infusion.md) | 마법이 무기에 스며든다. 무기는 1d6의 [역장](../../core-rules/damage-types/force.md) 피해를 추가로 주고 [가벼움](../../equipment/weapon-properties/light-weapon-property.md) 및 [투척](../../equipment/weapon-properties/thrown.md) 속성을 얻는다. 던지면 즉시 손으로 되돌아온다. |

## 상위 레벨에서

9레벨에 공격의 추가 피해가 **+3**으로 증가한다.

## 기술 정보

UID

`Shout_Rage_WildMagic`

## 상태: 격노

**[격노](../../conditions/rage-condition.md)**

지속 시간: 10턴

- 근접 무기와 즉석 무기, 비무장 타격, 물체 던지기로 2(9레벨에 3으로 증가)의 추가 피해를 준다.
- [물리](../../core-rules/damage.md) 피해에 [저항](../../core-rules/resistances.md)을 얻고, 근력 [판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.
- [주문](../../spells/spells.md)을 시전하거나 주문에 집중할 수 없다.

## 상태: 격노 방해됨

**[격노 방해됨](../../conditions/rage-impeded.md)**

지속 시간: 영구

- [중갑](../../equipment/armour/armour.md)의 무게에 짓눌려 있다. 갑옷을 벗기 전까지 [격노 중](rage.md)에도 추가 피해, 물리 피해 [저항](../../core-rules/damage.md), [근력](../../core-rules/abilities/strength.md) [판정](../../core-rules/abilities.md) 및 [내성 굴림](../../core-rules/saving-throws.md)의 [이점](../../core-rules/advantage.md)을 얻지 못한다.

## 습득 방법

클래스:

- 클래스 레벨 3: [야생 마법 (바바리안 하위 클래스)](../../classes/subclasses/wild-magic-barbarian-subclass.md)

## 버그

- 바바리안이 9레벨에 도달하면 이미 격노의 영향을 받는 중에도 이 버전의 격노를 사용할 수 있다.
- 격노의 영향을 받는 동안 주문 시전을 막는 상태는 격노: 야생 마법을 사용할 때 즉시 적용되지 않고, 야생 마법 격동이 일어난 뒤에 적용된다. 이 때문에 야생 마법 격동 직전의 아주 짧은 순간 동안 야생 마법 바바리안은 격노의 영향을 받으면서도 주문을 시전할 수 있다.
