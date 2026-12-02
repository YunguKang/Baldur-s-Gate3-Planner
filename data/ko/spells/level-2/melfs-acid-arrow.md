---
id: melfs-acid-arrow
title_en: Melf's Acid Arrow
title_ko: 멜프의 산성 화살
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Melf's_Acid_Arrow
source_revision: 373507
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Acid damage
uids:
- Projectile_AcidArrow
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 6~24': 4d4 Acid + 2d4 Acid (Delayed)
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Acid'
---

# 멜프의 산성 화살 (Melf's Acid Arrow)

**멜프의 산성 화살**은 [2레벨 방출술 주문](../spells.md)이다. 주문시전자가 마법 화살을 쏘아 명중 시, 그리고 대상의 다음 턴이 끝날 때 산성 피해를 줄 수 있게 해 준다.

## 설명

산성 물보라로 터지는 녹색 화살을 쏩니다. 즉시 4d4 [산성](../../core-rules/damage-types/acid.md) 피해를 주고, 대상의 다음 턴이 끝날 때 2d4 [산성](../../core-rules/damage-types/acid.md) 피해를 줍니다.

주문이 빗나가도 대상은 처음 피해의 절반을 받지만, 다음 턴이 끝날 때의 피해는 받지 않습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 6~24**: 4d4 [산성](../../core-rules/damage-types/acid.md)+ 2d4 [산성](../../core-rules/damage-types/acid.md) (지연)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)
  - 범위 생성: 산성

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 2레벨을 넘는 주문 슬롯 레벨마다 2d4 [산성](../../core-rules/damage-types/acid.md) 피해(명중 시와 대상의 턴이 끝날 때 각각 1d4 [산성](../../core-rules/damage-types/acid.md))를 추가로 준다.

## 기술 정보

UID

`Projectile_AcidArrow`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 멜프의 산성 화살

**[멜프의 산성 화살](https://bg3.wiki/wiki/Melf's_Acid_Arrow_(condition))**

지속 시간: 1턴

- 영향을 받은 개체는 자신의 턴이 끝날 때 2d4 [산성](../../core-rules/damage-types/acid.md) 피해를 받는다.

## 범위: 산성

**[산성](../../core-rules/surfaces/acid-surface.md)**효과 범위: 2 m (7 ft) 반경 [방어력](../../core-rules/armour-class.md)을 2 감소시킨다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 산성 **[산성](../../conditions/acid-condition.md)**지속 시간: 지면 효과 위에 있는 동안 • [방어력](../../core-rules/armour-class.md)을 2 감소시킨다.

## 습득 방법

클래스:

- 클래스 레벨 3: [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (늪)
- 클래스 레벨 7: [비술 기사](../../classes/subclasses/eldritch-knight.md)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md)

아이템으로 부여:

- [마코헤시키르](../../equipment/weapons/markoheshkir.md) (재충전: [짧은 휴식](../../core-rules/resting.md))
- [멜프의 첫 지팡이](../../equipment/weapons/melfs-first-staff.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [멜프의 산성 화살 두루마리](https://bg3.wiki/wiki/Scroll_of_Melf's_Acid_Arrow)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

멜프의 산성 화살의 주문 영창은 **Dissolvē**로, 라틴어 명령형 *"녹아라!"*이다.
