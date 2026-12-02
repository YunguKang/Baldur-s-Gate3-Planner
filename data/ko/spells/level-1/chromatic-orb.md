---
id: chromatic-orb
title_en: Chromatic Orb
title_ko: 색채 보주
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Chromatic_Orb
source_revision: 417045
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Acid damage
- Sources of Cold damage
- Sources of Fire damage
- Sources of Lightning damage
- Sources of Poison damage
- Sources of Thunder damage
uids:
- Projectile_ChromaticOrb
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
---

# 색채 보주 (Chromatic Orb)

> 이에 대응하는 [사원소의 길](../../classes/subclasses/way-of-the-four-elements.md) 몽크 주문은 [원소 균형의 구체](../../features/actions/sphere-of-elemental-balance.md)를 참조.

**색채 보주**는 [1레벨 방출술 주문](../spells.md)이다. 주문시전자가 에너지 구체를 발사해 선택한 피해 유형으로 적에게 피해를 줄 수 있게 해 준다.

## 설명

에너지 구체를 던집니다.

3d8의 [천둥](../../core-rules/damage-types/thunder.md) 피해를 주거나, **2d8**의 [산성](../../core-rules/damage-types/acid.md), [냉기](../../core-rules/damage-types/cold.md), [화염](../../core-rules/damage-types/fire.md), [번개](../../core-rules/damage-types/lightning.md), [독](../../core-rules/damage-types/poison.md) 피해 중 하나를 주고 [지면 효과](../../core-rules/surfaces/surfaces.md)를 만듭니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

- [상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 1레벨을 초과하는 주문 슬롯 레벨마다 선택한 유형의 피해를 **1d8** 추가로 준다.

## 기술 정보

UID

`Projectile_ChromaticOrb`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 변형

- [색채 보주: 산성](https://bg3.wiki/wiki/Chromatic_Orb:_Acid)
- [색채 보주: 냉기](https://bg3.wiki/wiki/Chromatic_Orb:_Cold)
- [색채 보주: 화염](https://bg3.wiki/wiki/Chromatic_Orb:_Fire)
- [색채 보주: 번개](https://bg3.wiki/wiki/Chromatic_Orb:_Lightning)
- [색채 보주: 독](https://bg3.wiki/wiki/Chromatic_Orb:_Poison)
- [색채 보주: 천둥](https://bg3.wiki/wiki/Chromatic_Orb:_Thunder)

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- 7레벨 이상에서 [섬뜩한 영창](../../features/other/eldritch-invocation.md) [고대 비밀의 서](../../features/passive/book-of-ancient-secrets.md)를 선택한 [워락](../../classes/warlock.md)에게도 부여된다. 이렇게 얻은 경우 주문은 [긴 휴식](../../core-rules/resting.md)마다 한 번 시전할 수 있고 [주문 슬롯](../spells.md)을 소모하지 않는다.
- [위저드](../../classes/wizard.md)는 [색채 보주 두루마리](https://bg3.wiki/wiki/Scroll_of_Chromatic_Orb)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.
