---
id: absorb-elements
title_en: Absorb Elements
title_ko: 원소 흡수
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Absorb_Elements
source_revision: 432033
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Bugs
- Passive features
uids:
- Absorb_Elements_Passive
- Interrupt_AbsorbElements
---

# 원소 흡수 (Absorb Elements)

**원소 흡수**는 지속 효과 특성/반응으로, 사용자를 대상으로 한 다음 원소 공격의 피해를 절반 흡수하고, 사용자의 다음 공격에 그 원소 유형으로 추가 1d6 피해를 더한다.

## 설명

[짧은 휴식](../../core-rules/resting.md)당 한 번 원소 피해를 흡수합니다. 당신을 대상으로 한 다음 원소 공격에서 절반의 피해만 받고, 다음 공격에서 그 원소 유형으로 추가 1d6 피해를 줍니다.

## 기술 정보

UID

`Absorb_Elements_Passive`

## 반응: 원소 흡수

원소 흡수 (반응)

[짧은 휴식](../../core-rules/resting.md)당 한 번 원소 피해를 흡수합니다. 당신을 대상으로 한 다음 원소 공격에서 절반의 피해만 받고, 다음 공격에서 그 원소 유형으로 추가 1d6 피해를 줍니다.

- 대상: 자신
- 재충전: [짧은 휴식](../../core-rules/resting.md)
- 묻기
- UID `Interrupt_AbsorbElements`

## 상태: 원소 흡수: 산성 피해

**[원소 흡수: 산성 피해](../../conditions/absorb-elements-acid-damage.md)**

지속 시간: 2턴

- 영향받은 개체는 다음에 무기로 피해를 줄 때 추가로 1d6 [산성](../../core-rules/damage-types/acid.md) 피해를 준다.

## 상태: 원소 흡수: 냉기 피해

**[원소 흡수: 냉기 피해](../../conditions/absorb-elements-cold-damage.md)**

지속 시간: 2턴

- 영향받은 개체는 다음에 무기로 피해를 줄 때 추가로 1d6 [냉기](../../core-rules/damage-types/cold.md) 피해를 준다.

## 상태: 원소 흡수: 화염 피해

**[원소 흡수: 화염 피해](../../conditions/absorb-elements-fire-damage.md)**

지속 시간: 2턴

- 영향받은 개체는 다음에 무기로 피해를 줄 때 추가로 1d6 [화염](../../core-rules/damage-types/fire.md) 피해를 준다.

## 상태: 원소 흡수: 번개 피해

**[원소 흡수: 번개 피해](../../conditions/absorb-elements-lightning-damage.md)**

지속 시간: 2턴

- 영향받은 개체는 다음에 무기로 피해를 줄 때 추가로 1d6 [번개](../../core-rules/damage-types/lightning.md) 피해를 준다.

## 상태: 원소 흡수: 천둥 피해

**[원소 흡수: 천둥 피해](../../conditions/absorb-elements-thunder-damage.md)**

지속 시간: 2턴

- 영향받은 개체는 다음에 무기로 피해를 줄 때 추가로 1d6 [천둥](../../core-rules/damage-types/thunder.md) 피해를 준다.

## 습득 방법

장비로 부여:

- [원소 흡수의 망토](../../equipment/cloaks/cloak-of-elemental-absorption.md)
- [위브의 망토](../../equipment/cloaks/cloak-of-the-weave.md)

## 비고

- 이 반응은 발동 시 해당 원소 피해 유형에 대한 [저항](../../core-rules/resistances.md)을 부여하는 방식으로 피해를 절반으로 줄인다. 저항은 중첩되지 않으므로, 사용자가 이미 해당 저항을 가지고 있다면 피해가 더 줄지 않는다.
- 원소 흡수는 한 번의 무기 공격에 피해 보너스를 [여러 번](../../core-rules/damage-mechanics.md) 적용할 수 있다.

## 버그

- [별 형상](starry-form.md)의 영향을 받는 동안에는 이 반응을 쓸 수 없다.
