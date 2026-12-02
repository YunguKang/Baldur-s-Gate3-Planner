---
id: sleep
title_en: Sleep
title_ko: 수면
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Sleep
source_revision: 433002
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
uids:
- Target_Sleep
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: Creatures with cumulative HP less than 24'
---

# 수면 (Sleep)

**수면**은 [1레벨 환혹술 주문](../spells.md)이다. 주문시전자가 의식이 있는 크리처를 일시적으로 깊은 잠에 빠뜨릴 수 있게 해 준다.

## 설명

크리처들을 마법의 잠에 빠뜨립니다. [생명력](../../core-rules/hit-points.md) 합계가 24 이하가 되도록 대상을 선택합니다.

이 상태는 피해를 받으면 끝납니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 대상: 누적 HP가 24 미만인 크리처

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 더 높은 레벨에서는 생명력이 더 많은 크리처에게 영향을 준다. 이 주문이 영향을 줄 수 있는 크리처의 생명력 합계가 레벨당 8씩 늘어난다.

## 기술 정보

UID

`Target_Sleep`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 수면

**[수면](../../conditions/sleeping.md)**

지속 시간: 2턴

- 수면 상태인 크리처는 이동하거나 행동할 수 없다.
- 또한 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다.
- 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 공격자가 1.5 m (5 ft) 이내에 있으면 명중한 공격은 모두 [치명타](../../core-rules/critical-hit.md)가 된다.
- 피해를 받거나, [젖음](../../conditions/wet.md) 상태가 되거나, [돕기](../../features/actions/help.md)를 받거나, [밀쳐지면](../../features/actions/shove.md) 제거된다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [지식 권역](../../classes/subclasses/knowledge-domain.md) (권역 주문), [대요정](../../classes/subclasses/the-archfey.md), [용의 혈통](../../classes/subclasses/draconic-bloodline.md) (브래스/화염 혈통)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

특성으로 부여:

- [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md)
- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [수면 두루마리](https://bg3.wiki/wiki/Scroll_of_Sleep)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문은 [언데드](../../races/undead.md)나 마법적 수면에 면역인 크리처에게는 쓸 수 없다. 마법적 수면 면역은 [요정 혈통](../../features/passive/fey-ancestry.md)을 가진 종족에서 가장 흔히 볼 수 있다. 이 면역을 타고나지 않은 경우, [비할 데 없는 집중의 영약](../../items/consumables/elixir-of-peerless-focus.md)이 같은 효과를 준다.
- 이 주문은 이미 [의식 불명](../../conditions/technical/unconscious-status-group.md)의 영향을 받고 있는 크리처에게는 쓸 수 없다.
