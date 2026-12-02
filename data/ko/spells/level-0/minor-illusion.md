---
id: minor-illusion
title_en: Minor Illusion
title_ko: 하급 환영
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Minor_Illusion
source_revision: 439916
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Illusion spells
- Actions
- Summoning actions
- Spells that can be cast while silenced
uids:
- Target_MinorIllusion
properties:
  Cost: Action
  Details: 'Range: 18 m (60 ft)'
---

# 하급 환영 (Minor Illusion)

**하급 환영**은 [소마법 (환영술)](../spells.md)이다. [단순한 환영](https://bg3.wiki/wiki/Cat_(Minor_Illusion))을 만들어 크리처의 주의를 끌거나 유인한다.

## 설명

근처의 크리처가 조사하러 오게 만드는 환영을 만든다.

이 주문을 시전하는 동안 숨음 상태를 유지할 수 있다.

이 주문은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 18 m (60 ft)

## 기술 정보

UID

`Target_MinorIllusion`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IgnoreSilence](https://bg3.wiki/wiki/IgnoreSilence_(spell_flag)), [투명](https://bg3.wiki/wiki/Invisible_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [은신](https://bg3.wiki/wiki/Stealth_(spell_flag))

## 크리처: 고양이 (하급 환영)

| [근력](../../core-rules/abilities/strength.md) **0** (-5) | [민첩](../../core-rules/abilities/dexterity.md) **0** (-5) | [건강](../../core-rules/abilities/constitution.md) **0** (-5) | [지능](../../core-rules/abilities/intelligence.md) **0** (-5) | [지혜](../../core-rules/abilities/wisdom.md) **0** (-5) | [매력](../../core-rules/abilities/charisma.md) **0** (-5) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 10턴 | 10턴 | 10턴 |
| 생명력 | 생명력 | 생명력 | 1 | 1 | 1 |
| 방어력 | 방어력 | 방어력 | 10 | 10 | 10 |
| 이동 속도 | 이동 속도 | 이동 속도 | 0 m (0 ft) | 0 m (0 ft) | 0 m (0 ft) |

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비술 기사](../../classes/subclasses/eldritch-knight.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md), [그림자의 길](../../classes/subclasses/way-of-shadow.md)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md), [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md), [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md), [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 이 소마법은 [집중](../../core-rules/concentration.md)이 필요하지 않다.
- [투명](../../conditions/invisible.md) 상태를 해제하지 않는다.
- 게임 전체에 걸쳐 쓸모가 크다.
  - 조사에 성공한 크리처가 없으면 10턴 동안 지속된다.
  - [환영술 학파](../../classes/subclasses/illusion-school.md) 위저드는 [추가 행동](../../core-rules/resources.md)으로 [향상된 하급 환영](improved-minor-illusion.md)을 시전할 수 있으며, 이쪽은 20턴 동안 지속된다.
  - NPC가 환영을 "조사"하는 데 성공하면 환영은 사라진다.
    - 전투 *밖*에서는 이 소마법을 쓰면 대부분의 NPC가 환영 쪽으로 걸어와 주위를 둘러싼다. 실제 조사 기술 판정은 없으며, 걸어오는 시간을 빼고 ~1턴이 지나면 자동으로 "조사"에 성공한다. 선제 기습을 준비할 때 특히 치명적일 수 있다(예: 잠재적 대상 여럿을 좁은 범위로 유인한 뒤 [화염구](../level-3/fireball.md)로 타격).
    - 전투 *중*에는 조사 판정과 관계없이 적이 환영 쪽으로 몸을 돌린다. 적이 환영을 조사하는 데 성공하려면 고정 난이도 15의 조사 판정에 성공해야 한다. 적이 실패하면 환영은 남으며, 대상 우선순위가 허용하면 적이 환영 쪽으로 걸어가거나 환영을 공격할 수도 있다.
  - 환영을 [함정](../../core-rules/trap.md) 위에 놓으면 함정이 작동한다.
  - 환기구 위에 놓으면 실제 아이템을 올려놓았을 때와 마찬가지로 가스가 나오지 못하게 막는다.
- 기존 환영이 끝나기 전에 다시 시전하면, 지켜보던 이들은 새 환영을 조사하러 이동하지 않는다.
