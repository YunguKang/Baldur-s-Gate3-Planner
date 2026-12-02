---
id: bursting-sinew
title_en: Bursting Sinew
title_ko: 터지는 힘줄
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Bursting_Sinew
source_revision: 404058
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Necromancy spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Actions
- Sources of Piercing damage
- Patch 8 content
uids:
- Target_BurstingSinew
properties:
  Cost: Action
  'Damage: 1~10': 1d10 Piercing (Dexterity Saving Throw to negate)
  Details:
  - DEX Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: 1 fresh corpse'
---

# 터지는 힘줄 (Bursting Sinew)

**터지는 힘줄**은 [소마법 (사령술)](../spells.md)이다. 시전자가 시체를 터뜨려 작은 효과 범위에 피해를 줄 수 있게 해 준다.

## 설명

시체를 폭발시켜 주변에 있는 자들을 꿰뚫습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~10**: 1d10 [관통](../../core-rules/damage-types/piercing.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 무효)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 3 m (10 ft) 반경
  - 대상: 갓 죽은 시체 1구

## 상위 레벨에서

- [캐릭터 레벨](../../core-rules/character-level.md) 5에서 피해가 2d10 [관통](../../core-rules/damage-types/piercing.md)으로 증가한다.
- 캐릭터 레벨 10에서 피해가 3d10 [관통](../../core-rules/damage-types/piercing.md)으로 증가한다.

## 기술 정보

UID

`Target_BurstingSinew`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 1: [클레릭](../../classes/cleric.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 3: [비술 기사](../../classes/subclasses/eldritch-knight.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

재주로 부여: [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md), [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md), [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 이 피해는 비마법 피해로 취급되므로, 비마법 관통 피해에 저항이 있는 크리처는 절반의 피해만 받는다.
- 시체는 [점액](../../creatures/ooze.md), [식물](../../races/plant.md), [구조물](../../creatures/construct.md), [원소](../../races/elemental.md)가 아니어야 한다. 그 밖의 크리처 유형은 모두 가능하다.
- 시체는 "갓 죽은" 상태여야 한다. 이는 [망자와 대화](../level-3/speak-with-dead.md)와 같은 기준이다. 마지막으로 받은 피해가 [화염](../../core-rules/damage-types/fire.md), [광휘](../../core-rules/damage-types/radiant.md), [산성](../../core-rules/damage-types/acid.md)이어서 죽었다면 그 시체는 망자와 대화에도 이 소마법에도 쓸 수 없다.
- 이 주문을 사용하면 대상 시체는 내장 더미가 되어, 이 주문에 다시 쓸 수 없고 [망자 조종](../level-3/animate-dead.md) 같은 주문으로 되살릴 수도 없다.
- 죽음 권역 클레릭의 특성 [사신](../../features/passive/reaper.md)이 있으면 이 소마법을 서로 다른 시체 둘에 동시에 이중 시전할 수 있다. 효과 범위가 겹치면 겹친 곳에 있는 크리처는 두 폭발 모두에서 피해를 받는다. 이중 시전할 수 있는 몇 안 되는 효과 범위 주문 중 하나다.
- 소서러는 [변형 마법: 이중 주문](../../features/passive/metamagic-twinned-spell.md)으로 이 소마법을 이중 시전할 수 없다.
