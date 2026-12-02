---
id: toll-the-dead
title_en: Toll the Dead
title_ko: 망자의 종소리
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Toll_the_Dead
source_revision: 404057
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Necromancy spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
- Sources of Necrotic damage
- Bugs
- Patch 8 content
uids:
- Target_TollTheDead
properties:
  Cost: Action
  'Damage: 1~12': 1d12 Necrotic (1d8 Necrotic if the target is at full health)
  Details:
  - 'WIS Save (On Save: Damage is negated)'
  - 'Range: 18 m (60 ft)'
---

# 망자의 종소리 (Toll the Dead)

**망자의 종소리**는 [소마법 (사령술)](../spells.md)이다. [사령](../../core-rules/damage-types/necrotic.md) 피해를 주며, 대상이 이미 피해를 받은 상태라면 피해가 늘어난다.*[참고: 버그]*

## 설명

다가오는 파멸의 종을 울립니다. 대상의 생명력이 가득 차 있으면 대신 1d8 [사령](../../core-rules/damage-types/necrotic.md) 피해를 줍니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~12**: 1d12 [사령](../../core-rules/damage-types/necrotic.md) (대상의 생명력이 가득 차 있으면 1d8 [사령](../../core-rules/damage-types/necrotic.md))
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 피해 무효)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

- [캐릭터 레벨](../../core-rules/character-level.md) 5에서 피해가 2d12 [사령](../../core-rules/damage-types/necrotic.md)으로 늘어난다 (피해를 받지 않은 대상에게는 2d8 [사령](../../core-rules/damage-types/necrotic.md)).
- 캐릭터 레벨 10에서 피해가 3d12 [사령](../../core-rules/damage-types/necrotic.md)으로 늘어난다 (피해를 받지 않은 대상에게는 3d8 [사령](../../core-rules/damage-types/necrotic.md)).

## 기술 정보

UID

`Target_TollTheDead`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 1: [클레릭](../../classes/cleric.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 3: [비술 기사](../../classes/subclasses/eldritch-knight.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

재주로 부여: [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md), [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md), [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 망자의 종소리의 주문 영창은 **Mortalis**로, 라틴어로 *"필멸의"*라는 뜻이다.

## 버그

- 이 소마법의 피해 작동 방식에 대한 설명은 오해를 부를 소지가 있다고 볼 수 있다. 이 주문의 코드는 대상의 생명력이 *100%*가 아니라 *99%* 이하인지를 검사한다. 따라서 생명력 총량이 큰 대상은 아주 조금만 다친 상태라면 망자의 종소리가 여전히 d8 피해만 줄 수 있다 (d12로 늘어나지 않는다).
