---
id: ray-of-frost
title_en: Ray of Frost
title_ko: 서리 광선
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Ray_of_Frost
source_revision: 422178
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Cantrips
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Cold damage
- Cold Damage
uids:
- Projectile_RayOfFrost
properties:
  Cost: Action
  'Damage: 1~8': 1d8 Cold
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
---

# 서리 광선 (Ray of Frost)

> 이에 대응하는 [사원소의 길](../../classes/subclasses/way-of-the-four-elements.md) 몽크 주문은 [산의 냉기](../../features/actions/chill-of-the-mountain.md)를 참조.

**서리 광선**은 [소마법 (방출술)](../spells.md)이다. 대상에게 [냉기](../../core-rules/damage-types/cold.md) 피해를 주고 느리게 만든다.

## 설명

대상의 [이동 속도](../../core-rules/resources.md)를 3 m (10 ft) 줄입니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~8**: 1d8 [냉기](../../core-rules/damage-types/cold.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

- [캐릭터 레벨](../../core-rules/character-level.md) 5에서 피해가 2d8 [냉기](../../core-rules/damage-types/cold.md)로 증가한다.
- 캐릭터 레벨 10에서 피해가 3d8 [냉기](../../core-rules/damage-types/cold.md)로 증가한다.

## 기술 정보

UID

`Projectile_RayOfFrost`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 서리 광선

**[서리 광선](https://bg3.wiki/wiki/Ray_of_Frost_(condition))**

지속 시간: 1턴

- [이동 속도](../../core-rules/resources.md)가 3 m (10 ft) 감소한다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비술 기사](../../classes/subclasses/eldritch-knight.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)
- [주문 저격수](../../features/passive/spell-sniper.md)

아이템으로 부여:

- [애도의 서리](../../equipment/weapons/mourning-frost.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [서리 광선 두루마리](https://bg3.wiki/wiki/Scroll_of_Ray_of_Frost)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 하이 엘프와 하이 하프엘프의 종족 버전 소마법은 [위저드](../../classes/wizard.md) 주문 목록에서 온 것으로, 캐릭터의 클래스와 관계없이 [지능](../../core-rules/abilities/intelligence.md)을 주문 시전 능력치로 사용한다.
- 이 주문을 [화염](../../core-rules/surfaces/fire-surface.md) 지면 효과에 시전하면 불이 꺼진다. 횃불, 화로, 모닥불 등 불이 붙은 다른 물체도 끈다.
- 액체(물이나 피) 지면 효과나 그 위에 서 있는 대상을 직접 맞히면 액체 지면 효과가 얼어붙으며, 그 위에 서 있는 모두는 즉시 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)을 굴려야 하고 실패하면 [넘어짐](../../conditions/prone.md) 상태가 된다.
- [젖음](../../conditions/wet.md) 상태인 대상에게 이 주문을 시전하면 [취약](../../core-rules/resistances.md) 때문에 피해가 두 배가 된다.
- 서리 광선의 주문 영창은 **Glacies**로, 라틴어로 *"얼음"*이라는 뜻이다.
