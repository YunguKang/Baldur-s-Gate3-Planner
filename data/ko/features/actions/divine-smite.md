---
id: divine-smite
title_en: Divine Smite
title_ko: 신성한 강타
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Divine_Smite
source_revision: 426307
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Melee weapon attacks
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Target_Smite_Divine
- Target_Smite_Divine_2
- Target_Smite_Divine_3
- Target_Smite_Divine_4
- Target_Smite_Divine_5
- Target_Smite_Divine_6
- Interrupt_Smite_Divine
- Interrupt_Smite_Divine_Critical
properties:
  Cost: Action
  Cost on hit: Level 1 Spell Slot
  'Damage: 3~24': Normal weapon damage + 2d8 Radiant + 1d8 Radiant (If the target is undead or a fiend)
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
---

# 신성한 강타 (Divine Smite)

> 이 문서는 신성한 강타를 가하는 행동을 다룬다. 공격한 뒤 신성한 강타를 적용하는 반응은 [신성한 강타 (반응)](divine-smite-reaction.md) 문서를, 강타에 관한 일반 정보는 [강타](../../spells/other/smite.md) 문서를 참고.

신성한 강타는 [팔라딘](../../classes/paladin.md)이 [주문 슬롯](../../spells/spells.md)을 소모해 근접 무기 공격으로 추가 [광휘](../../core-rules/damage-types/radiant.md) 피해를 주는, 주문과 비슷한 능력이다.

## 설명

무기가 추가로 2d8 [광휘](../../core-rules/damage-types/radiant.md)[DRS](../../core-rules/damage-mechanics.md) 피해를 줍니다. [악마](../../races/fiend.md)나 [언데드](../../races/undead.md)를 공격하면 [광휘](../../core-rules/damage-types/radiant.md) 피해가 1d8 늘어납니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [1레벨 주문 슬롯](../../spells/spells.md)
- **피해: 3~24**: 일반 무기 피해+ 2d8 [광휘](../../core-rules/damage-types/radiant.md)+ 1d8 [광휘](../../core-rules/damage-types/radiant.md) (대상이 언데드나 악마일 때)
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 일반 무기 사거리

## 상위 레벨에서

- 신성한 강타를 2레벨 이상으로 시전하면 1레벨을 넘는 [주문 슬롯 레벨](../../spells/spells.md)마다 피해가 1d8 [광휘](../../core-rules/damage-types/radiant.md)씩 늘어난다. 이 피해는 5d8이 상한이므로, 4레벨을 넘는 주문 슬롯을 써도 피해는 더 늘지 않는다.

## 기술 정보

UIDs

`Target_Smite_Divine`

기본 주문

`Target_Smite_Divine_2`

2레벨로 상위 시전, 3d8 피해

`Target_Smite_Divine_3`

3레벨로 상위 시전, 4d8 피해

`Target_Smite_Divine_4`

4레벨로 상위 시전, 5d8 피해

`Target_Smite_Divine_5`

5레벨로 상위 시전, 여전히 5d8 피해

`Target_Smite_Divine_6`

6레벨로 상위 시전, 여전히 5d8 피해

주문 플래그

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 반응: 신성한 강타 (반응)

[신성한 강타](divine-smite-reaction.md) (1레벨 주문 슬롯)

무기가 추가로 2d8 [광휘](../../core-rules/damage-types/radiant.md) 피해를 줍니다. [악마](../../races/fiend.md)나 [언데드](../../races/undead.md)를 공격하면 [광휘](../../core-rules/damage-types/radiant.md) 피해가 1d8 늘어납니다.

이 반응은 [치명타](../../core-rules/critical-hit.md)에는 발동하지 않습니다.

- UID `Interrupt_Smite_Divine`

## 반응: 치명타 시 신성한 강타

[치명타 시 신성한 강타](divine-smite-on-critical-hit.md) (1레벨 주문 슬롯)

무기가 추가로 4d8 [광휘](../../core-rules/damage-types/radiant.md) 피해를 줍니다. [악마](../../races/fiend.md)나 [언데드](../../races/undead.md)를 공격하면 [광휘](../../core-rules/damage-types/radiant.md) 피해가 2d8 늘어납니다.

이 반응은 [치명타](../../core-rules/critical-hit.md)를 적중시켰을 때만 발동합니다.

- UID `Interrupt_Smite_Divine_Critical`

## 습득 방법

클래스:

- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)

## 비고

- 모든 강타 변형에 적용되는 추가 세부 사항은 [강타](../../spells/other/smite.md) 문서를 참고.

## 버그

- 이 행동의 [1레벨 주문 슬롯](../../spells/spells.md) 버전은 코드의 재정의 때문에 명예 모드에서 공격 애니메이션이 바뀐다.
- 이 행동의 [3레벨 주문 슬롯](../../spells/spells.md) 버전은 효과음 두 개를 동시에 잘못 재생하며, 그중 하나는 팔라딘의 하위 클래스 전용 효과음이다.
- 이 행동의 [4레벨 주문 슬롯](../../spells/spells.md), [5레벨 주문 슬롯](../../spells/spells.md), [6레벨 주문 슬롯](../../spells/spells.md) 버전은 공격으로 쓸 때 명예 모드에서 DRS를 잃지 않지만, 같은 레벨의 [반응](divine-smite-reaction.md) 버전은 잃는다.
