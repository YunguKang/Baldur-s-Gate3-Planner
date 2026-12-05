---
id: tides-of-chaos
title_en: Tides of Chaos
title_ko: 혼돈의 조류
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Tides_of_Chaos
source_revision: 441517
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Bugs
- Class features
- Passive features
- Toggleable passive features
uids:
- TidesOfChaos
- TidesOfChaos_Unlock
- Interrupt_TidesOfChaos
properties:
  _: Toggleable
---

# 혼돈의 조류 (Tides of Chaos)

**혼돈의 조류**는 [야생 마법](../../classes/subclasses/wild-magic-sorcerer-subclass.md) 소서러의 켜고 끌 수 있는 지속 효과 특성/반응으로, 소서러의 다음 능력 판정에 [이점](../../core-rules/advantage.md)을 준다. 이 특성이 발동한 뒤 다음에 시전하는 주문은 평소의 5%가 아니라 50% 확률로 야생 마법 격동을 일으킨다.

## 설명

활성화하면 다음 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md), [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

이후 [야생 마법](wild-magic-passive-feature.md) 격동 확률이 증가한다.

## 속성

- **세부 정보**

- 켜고 끌 수 있음

## 기술 정보

UIDs

`TidesOfChaos`

주 지속 효과

`TidesOfChaos_Unlock`

반응을 해금하는 숨겨진 지속 효과

속성 플래그: Highlighted, IsToggled, ToggledDefaultAddToHotbar

활성화 컨텍스트: `OnAbilityCheck`, `OnLongRest`, `OnShortRest`, `OnStatusApplied`

스탯 펑터 컨텍스트: `OnAbilityCheck`

## 반응: 혼돈의 조류

혼돈의 조류 (혼돈의 조류 충전)

다음 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md), [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다. 이후 [야생 마법](wild-magic-passive-feature.md) 격동 확률이 증가한다.

- 묻기
- UID `Interrupt_TidesOfChaos`

## 상태: 혼돈의 조류

**[혼돈의 조류](../../conditions/tides-of-chaos-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- [야생 마법](wild-magic-passive-feature.md) 격동 확률이 (50%로) 증가한다.
- 1레벨 이상의 주문을 시전해 [야생 마법](wild-magic-passive-feature.md) 판정을 굴린 직후 사라진다.

## 습득 방법

클래스:

- 클래스 레벨 1: [야생 마법 (소서러 하위 클래스)](../../classes/subclasses/wild-magic-sorcerer-subclass.md)

## 비고

- 야생 마법 소서러는 [혼돈의 조류 충전](../other/tides-of-chaos-charge.md) 1을 받으며, 이는 [짧은 휴식](../../core-rules/resting.md)이나 [긴 휴식](../../core-rules/resting.md)을 할 때마다 회복된다.
- 보통은 레벨이 있는 주문을 시전할 때마다 d20을 굴린다. 결과가 20이면 격동이 발동한다. 혼돈의 조류는 [난이도](../../core-rules/dice-rolls.md) (DC)를 11로 낮춘다 (즉, 50% 확률).
- [반응](../../core-rules/resources.md)으로 발동하지만 [반응](../../core-rules/resources.md) 자원을 소모하지 않는다.
- [페이와일드 불꽃의 반지](../../equipment/rings/ring-of-feywild-sparks.md)는 야생 마법 격동 확률을 100%로 만든다.

## 버그

- 혼돈의 조류는 캐릭터의 다음 능력 판정에 이점을 주는 같은 이름의 켜고 끌 수 있는 지속 효과를 부여한다. 처음 얻었을 때 이 지속 효과는 기본값이 "꺼짐"이며, 캐릭터가 짧은 휴식이나 긴 휴식을 마치거나, 능력 판정을 하거나, 상태를 받기 전까지는 "켜짐"으로 바꿀 수 없다.
- 대화가 시작되기 전에 지속 효과를 켜 두었다면, 대화 선택지로 하는 굴림의 "보너스 추가" 메뉴에 혼돈의 조류가 선택지로 나타나지 않는다.

## 간단 미리보기

활성화하면 다음 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md), [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다. 이후 [야생 마법](wild-magic-passive-feature.md) 격동 확률이 증가한다.
