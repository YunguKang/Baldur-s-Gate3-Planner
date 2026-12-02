---
id: revivify
title_en: Revivify
title_ko: 소생
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Revivify
source_revision: 422342
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Actions
- Bugs
uids:
- Teleportation_Revivify
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 9 m (30 ft) Radius'
---

# 소생 (Revivify)

> 이 문서는 주문에 관한 것이다. 두루마리는 [소생 두루마리](../../items/consumables/scroll-of-revivify.md)를 참고.

**소생**은 [3레벨 사령술 주문](../spells.md)이다. 주문시전자가 생명력이 0인 [동료](../../characters/companions.md)를 되살릴 수 있게 해 준다.

## 설명

동료를 소생시킵니다. 동료는 [생명력](../../core-rules/hit-points.md) 1로 되살아납니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - 효과 범위: 9 m (30 ft) 반경

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Teleportation_Revivify`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 5: [클레릭](../../classes/cleric.md), [생명 권역](../../classes/subclasses/life-domain.md) (권역 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 9: [팔라딘](../../classes/paladin.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [소생의 손](https://bg3.wiki/wiki/The_Reviving_Hands) (재충전: [긴 휴식](../../core-rules/resting.md))
- [소생 두루마리](../../items/consumables/scroll-of-revivify.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [소생 두루마리](../../items/consumables/scroll-of-revivify.md)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 *없다*.

## 비고

- 이 주문은 `BLOCK_RESURRECTION` 태그가 없는 [사망](../../conditions/dead.md) 또는 [쓰러짐](../../conditions/downed.md) 상태의 동료 캐릭터만 대상으로 삼을 수 있다.
- 소생의 대상은 주문의 효과 범위 안에서 위치를 옮길 수 있다.

## 버그

- 이 주문의 두 번째 선택에서도 사망한 캐릭터를 대상으로 삼을 수 있다. 그렇게 하면 둘의 위치가 서로 바뀌고, 처음에 선택한 사망 또는 쓰러짐 상태의 캐릭터만 소생한다.
