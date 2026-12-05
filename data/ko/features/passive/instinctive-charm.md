---
id: instinctive-charm
title_en: Instinctive Charm
title_ko: 본능적 매혹
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Instinctive_Charm
source_revision: 432711
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Class features
- Passive features
uids:
- InstinctiveCharm
- Interrupt_InstinctiveCharm
properties:
  Details: 'Cost: Reaction'
---

# 본능적 매혹 (Instinctive Charm)

**본능적 매혹**은 [환혹술 학파](../../classes/subclasses/enchantment-school.md) 위저드의 지속 효과 특성이자 반응으로, 공격자를 매혹해 공격을 중단시키고 막는다. 대상이 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하면 [긴 휴식](../../core-rules/resting.md) 후까지 다시 영향을 받지 않는다.

## 설명

자신을 공격하는 적을 [매혹](../../conditions/charmed.md)합니다. 적은 가능하면 [반응](../../core-rules/resources.md)으로 새로운 대상을 공격합니다.*[참고 사항 참조]*

## 속성

- **세부 정보**: 비용: [반응](../../core-rules/resources.md)

## 기술 정보

UID

`InstinctiveCharm`

속성 플래그: Highlighted

## 반응: 본능적 매혹

본능적 매혹 (반응)

자신을 공격하는 적을 [매혹](../../conditions/charmed.md)합니다. 적은 가능하면 새로운 대상을 공격합니다.

- 대상: 적 하나
- 묻기
- UID `Interrupt_InstinctiveCharm`

## 상태: 매혹

**[매혹](../../conditions/charmed.md)**

지속 시간: 1턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 주문시전자를 공격할 수 없습니다. 주문시전자는 대화에서 [매력](../../core-rules/abilities/charisma.md) [판정](../../core-rules/abilities.md)에 [이점](../../core-rules/advantage.md)을 얻습니다.

## 상태: 본능적 매혹: 영향받지 않음

**[본능적 매혹: 영향받지 않음](../../conditions/instinctive-charm-unaffected.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- [긴 휴식](../../core-rules/resting.md) 후까지 본능적 매혹의 영향을 받지 않습니다.

## 습득 방법

클래스:

- 클래스 레벨 6: [환혹술 학파](../../classes/subclasses/enchantment-school.md)

## 비고

- 일반적으로 크리처는 현재 전투 중인 적이 거는 매혹 효과에 대한 내성 굴림에 [이점](../../core-rules/advantage.md)을 얻는다. 그래서 이 행동의 내성 굴림은 항상 이점을 받고 굴린다.
- 이 반응은 다음과 같이 작동한다.
  - 공격자가 [명중 굴림](../../core-rules/attacks.md)으로 환혹술 위저드를 노린다. 무기, 주문, 비무장 명중 굴림이 모두 해당한다.
  - 환혹술 위저드는 공격이 이루어지기 전에 반응으로 본능적 매혹을 발동한다.
  - 내성 굴림에 실패하면 공격자의 행동이 중단되고 취소된다. 명중 굴림 주문의 주문 슬롯을 포함해, 공격에 쓴 자원도 모두 잃는다.
  - 공격자는 1턴 동안 환혹술 위저드에게 [매혹](../../conditions/charmed.md)된다.
  - 그런 다음 공격자는 [추가 공격](extra-attack.md)을 받는다. 공격자가 평소 그 특성을 쓸 수 없더라도, 발동시킨 공격이 주문이었더라도 받는다.
  - 이 추가 공격은 자유롭게 쓸 수 있지만 [매혹](../../conditions/charmed.md) 상태 때문에 위저드를 대상으로 삼을 수 없다. 설명과 달리 이 자유 공격을 쓰는 데 [반응](../../core-rules/resources.md)은 필요하지 않다.
  - 내성 굴림에 성공하면 공격자는 무기한 지속되는 [본능적 매혹: 영향받지 않음](../../conditions/instinctive-charm-unaffected.md) 상태를 얻고 공격은 정상적으로 이루어진다. 이 상태인 공격자에게는 본능적 매혹이 발동하지 않는다.
- 본능적 매혹이 적의 공격을 중단시키는 방식은 [주문 반격](../../spells/level-3/counterspell.md)과 매우 비슷하며, 환혹술 위저드를 노리는 공격에 작동한다는 점만 다르다. 애니메이션, 시각 효과, 소리까지 주문 반격과 똑같은 것을 쓴다.
