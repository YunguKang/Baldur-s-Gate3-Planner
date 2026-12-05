---
id: divine-smite-reaction
title_en: Divine Smite (reaction)
title_ko: 신성한 강타 (반응)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Smite_(reaction)
source_revision: 417817
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_Smite_Divine
- Interrupt_Smite_Divine_2
- Interrupt_Smite_Divine_3
- Interrupt_Smite_Divine_4
- Interrupt_Smite_Divine_5
- Interrupt_Smite_Divine_6
- DivineSmite
properties:
  Cost: Level 1 Spell Slot
  'Damage: 3~24': 2d8 Radiant + 1d8 Radiant (If the target is undead or a fiend)
---

# 신성한 강타 (반응) (Divine Smite (reaction))

> 이 문서는 명중 후 신성한 강타를 발동하는 반응에 관한 것이다. 신성한 강타를 직접 사용하는 행동은 [신성한 강타](divine-smite.md) 문서를 참고. 치명타 전용 버전은 [치명타 시 신성한 강타](divine-smite-on-critical-hit.md) 문서를 참고.

**신성한 강타**는 [신성한 강타](divine-smite.md)의 [팔라딘](../../classes/paladin.md) [반응](../../core-rules/resources.md) 옵션이다. [근접 무기 공격](https://bg3.wiki/wiki/Melee_Attack)을 명중시켰을 때 주문 슬롯을 소모해 신성한 강타를 사용할지 묻는다. [추가 공격](../passive/extra-attack.md)을 사용하거나 쌍수 무기 사용 시처럼 한 턴 안의 여러 공격에 발동할 수 있다.

## 설명

무기가 2d8 [광휘](../../core-rules/damage-types/radiant.md) 피해를 추가로 주며, [악마](../../races/fiend.md)나 [언데드](../../races/undead.md)를 공격할 때는 1d8 [광휘](../../core-rules/damage-types/radiant.md) 피해가 더 늘어난다.

이 반응은 [치명타](../../core-rules/critical-hit.md)에는 발동하지 않는다.

## 속성

- **비용**: [1레벨 주문 슬롯](../../spells/spells.md)
- **피해: 3~24**: 2d8 [광휘](../../core-rules/damage-types/radiant.md)+ 1d8 [광휘](../../core-rules/damage-types/radiant.md) (대상이 언데드 또는 악마인 경우)

## 상위 레벨에서

- 신성한 강타를 2레벨 이상으로 시전하면 1레벨을 넘는 [주문 슬롯 레벨](../../spells/spells.md)마다 피해가 1d8 [광휘](../../core-rules/damage-types/radiant.md)씩 증가한다. 이 피해는 5d8이 상한이므로 4레벨을 넘는 주문 슬롯을 사용해도 피해가 더 늘지 않는다.

## 기술 정보

UIDs

`Interrupt_Smite_Divine`

`Interrupt_Smite_Divine_2`

`Interrupt_Smite_Divine_3`

`Interrupt_Smite_Divine_4`

`Interrupt_Smite_Divine_5`

`Interrupt_Smite_Divine_6`

인터럽트 컨텍스트

`OnCastHit`

활성화 컨텍스트

`OnStatusApplied`, `OnStatusRemoved`

중첩

`DivineSmite`

## 습득 방법

기타 습득 방법:

- [신성한 강타](divine-smite.md)를 배운 뒤 얻는다.

## 비고

- [반응](../../core-rules/resources.md) 포인트를 소모하지 *않는다*.
- 이 반응은 [신성한 강타](divine-smite.md)가 아닌 모든 근접 무기 공격에 발동할 수 있다. 따라서 보조 손 공격, [가르기](cleave.md) 같은 [무기 행동](weapon-actions.md), [대형 무기의 달인: 추가 공격](../passive/great-weapon-master-bonus-attack.md) 같은 특수 공격에도 강타를 쓸 수 있다. [천둥의 강타](../../spells/level-1/thunderous-smite.md) 같은 강타 주문을 사용할 때도 발동할 수 있다. 행동을 통해 신성한 강타를 직접 사용하는 것은 기본 공격에 이 반응을 발동하는 것과 같다.
- 이 반응은 주문 슬롯 레벨마다 일반 명중용인 **신성한 강타**와 치명타용인 **신성한 강타: 치명타**로 나뉜다.
  - 즉 2레벨 주문 슬롯이 있으면 레벨마다 둘씩, 반응이 넷이 된다.
  - 기본적으로 신성한 강타: 치명타 반응은 자동 승인으로 설정되어 있고 신성한 강타는 꺼져 있다.
  - 게임 내에서 신성한 강타는 주문책의 클래스 행동 아래에 있다.
- 반응으로서의 신성한 강타는 투명 상태에서 공격할 때는 발동할 수 없다.
- 모든 강타 변형에 적용되는 추가 세부 사항은 [강타](../../spells/other/smite.md) 문서를 참고.
