---
id: animate-dead
title_en: Animate Dead
title_ko: 망자 조종
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Animate_Dead
source_revision: 439075
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Bugs
uids:
- Target_AnimateDead
properties:
  Cost: Action + Level 3 Spell Slot
  Details: 'Range: 3 m (10 ft)'
---

# 망자 조종 (Animate Dead)

> 이 문서는 플레이어가 쓸 수 있는 일반 주문을 다룬다. 다른 용법은 [망자 조종 (동음이의)](https://bg3.wiki/wiki/Animate_Dead_(disambiguation)) 문서를 참고한다.

**망자 조종**은 [3레벨 사령술 주문](../spells.md)이다. 주문시전자가 시체를 움직여 [언데드](../../races/undead.md) 하수인을 만들 수 있게 한다.

## 설명

전투 중이 아닐 때 시체를 움직여 언데드 하수인을 만든다.

대상은 중형 또는 소형 시체여야 한다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 3 m (10 ft)

## 상위 레벨에서

- 4레벨로 시전하면 1구 대신 [스켈레톤](https://bg3.wiki/wiki/Animate_Dead:_Skeleton_Squad)이나 [좀비](https://bg3.wiki/wiki/Animate_Dead:_Zombie_Battalion)를 최대 3구까지 일으킨다.
- 5레벨로 시전하면 [구울](https://bg3.wiki/wiki/Animate_Dead:_Ghoul)이나 [비행 구울](https://bg3.wiki/wiki/Animate_Dead:_Flying_Ghoul)을 일으킨다.
- 6레벨로 시전하면 1구 대신 [구울](https://bg3.wiki/wiki/Animate_Dead:_Ghoul_Pack)이나 [비행 구울](https://bg3.wiki/wiki/Animate_Dead:_Flying_Ghoul_Flock)을 최대 3구까지 일으킨다.

## 기술 정보

UID

`Target_AnimateDead`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [망자 조종: 스켈레톤](https://bg3.wiki/wiki/Animate_Dead:_Skeleton)
- [망자 조종: 좀비](https://bg3.wiki/wiki/Animate_Dead:_Zombie)
- [망자 조종: 스켈레톤 분대](https://bg3.wiki/wiki/Animate_Dead:_Skeleton_Squad)
- [망자 조종: 좀비 대대](https://bg3.wiki/wiki/Animate_Dead:_Zombie_Battalion)
- [망자 조종: 구울](https://bg3.wiki/wiki/Animate_Dead:_Ghoul)
- [망자 조종: 비행 구울](https://bg3.wiki/wiki/Animate_Dead:_Flying_Ghoul)
- [망자 조종: 구울 무리](https://bg3.wiki/wiki/Animate_Dead:_Ghoul_Pack)
- [망자 조종: 비행 구울 떼](https://bg3.wiki/wiki/Animate_Dead:_Flying_Ghoul_Flock)

## 습득 방법

클래스:

- 클래스 레벨 5: [클레릭](../../classes/cleric.md), [위저드](../../classes/wizard.md), [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문), [워락](../../classes/warlock.md) ([고서의 계약](../../features/passive/pact-of-the-tome.md)을 통해 긴 휴식당 한 번), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해), [사령술사](https://bg3.wiki/wiki/Necromancer) ([사령술 학파](../../classes/subclasses/necromancy-school.md)를 통해)
- 클래스 레벨 9: [맹세파기자](../../classes/subclasses/oathbreaker.md) (맹세 주문)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [뼈의 원](../../equipment/headwear/circle-of-bones.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [망자 조종 두루마리](https://bg3.wiki/wiki/Scroll_of_Animate_Dead)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 어떤 버전을 쓰든 시전자 한 명은 이 주문을 한 번에 하나만 유지할 수 있다. 언데드 소환수가 이미 있는 상태에서 다시 시전하면 이전 소환수는 해제된다.
- 사령술 학파 하위 클래스의 위저드는 주문의 각 레벨과 버전마다 언데드를 하나 더 일으킬 수 있다.
- 이렇게 소환한 언데드는 모두 근접 무기가 없으므로, 맹세파기자 팔라딘의 [증오의 오라](../../features/actions/aura-of-hate.md)의 영향을 받지 않는다.
- 소서러는 두루마리로 시전하는 망자 조종에 [이중 주문](../../features/passive/metamagic-twinned-spell.md)을 적용할 수 있지만, 크리처는 하나만 일어난다. 다른 하나는 시전자가 주문을 두 번 시전한 것처럼 즉시 파괴되며, 그 과정에서 [마술 점수](../../core-rules/sorcery-point.md)만 낭비된다.
- 시전자가 이 주문의 준비를 해제해도 소환한 언데드는 남는다.
- 시체 하나를 언데드를 일으키는 데 여러 번 다시 쓸 수 있다.

## 버그

- 변형을 고를 때 컨트롤러 UI는 주문이 기본적으로 시체 세 구를 대상으로 한다고 잘못 표시한다.
