---
id: bone-chill
title_en: Bone Chill
title_ko: 뼈 냉기
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Bone_Chill
source_revision: 442980
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Ranged spell attacks
- Actions
- Sources of Necrotic damage
uids:
- Target_ChillTouch
properties:
  Cost: Action
  'Damage: 1~8': 1d8 Necrotic
  Details:
  - Ranged Spell Attack Roll
  - 'Range: 18 m (60 ft)'
---

# 뼈 냉기 (Bone Chill)

**뼈 냉기**는 [소마법 (사령술)](../spells.md)이다. [사령](../../core-rules/damage-types/necrotic.md) 피해를 주고 대상이 [생명력](../../core-rules/hit-points.md)을 회복하지 못하게 한다.

## 설명

당신의 다음 턴까지 대상이 치유받지 못하게 합니다. 대상은 [쓰러짐](../../conditions/downed.md) 상태인 캐릭터를 도울 수 없습니다. 언데드 대상은 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~8**: 1d8 [사령](../../core-rules/damage-types/necrotic.md)
- **세부 정보**
  - 원거리 주문 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

- [캐릭터 레벨](../../core-rules/character-level.md) 5에서 피해가 2d8 [사령](../../core-rules/damage-types/necrotic.md)으로 증가한다.
- 캐릭터 레벨 10에서 피해가 3d8 [사령](../../core-rules/damage-types/necrotic.md)으로 증가한다.

## 기술 정보

UID

`Target_ChillTouch`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 뼈 냉기에 걸림

**[뼈 냉기에 걸림](https://bg3.wiki/wiki/Bone_Chilled)**

지속 시간: 1턴

- [생명력](../../core-rules/hit-points.md)을 회복할 수 없다.
- [쓰러짐](../../conditions/downed.md) 상태인 캐릭터를 도울 수 없다.
- 언데드라면 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 2: [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문)
- 클래스 레벨 3: [비술 기사](../../classes/subclasses/eldritch-knight.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)
- [주문 저격수](../../features/passive/spell-sniper.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [뼈 냉기 두루마리](https://bg3.wiki/wiki/Scroll_of_Bone_Chill)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문의 [하이 엘프](https://bg3.wiki/wiki/High_elf) 및 [하이 하프엘프](https://bg3.wiki/wiki/High_half-elf) 종족 버전은 [위저드](../../classes/wizard.md) 주문 목록에서 온 것이며, 캐릭터의 클래스와 관계없이 [지능](../../core-rules/abilities/intelligence.md)을 주문 시전 능력치로 사용한다.
- 이 주문은 D&D 5e에서 이름이 바뀐 몇 안 되는 주문 중 하나로, 거기서는 이름이 냉기의 손길이다.
- 뼈 냉기의 주문 영창은 *Timē*로, 라틴어 명령형 "두려워하라"이다.
