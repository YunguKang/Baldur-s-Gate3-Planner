---
id: counterspell
title_en: Counterspell
title_ko: 주문 반격
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Counterspell
source_revision: 444871
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Spells
- Level 3 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Reactions
- Bugs
uids:
- Target_Counterspell
- Interrupt_Counterspell
properties:
  Cost: Reaction + Level 3 Spell Slot
---

# 주문 반격 (Counterspell)

**주문 반격**은 [3레벨 방호술 주문](../spells.md)이다. 주문시전자가 다른 시전자의 주문 시전을 방해해 주문이 실패하고 아무 효과도 내지 못하게 할 수 있다.

## 설명

시전 중인 주문을 막으려고 시도합니다.

그 주문이 주문 반격에 사용한 주문 슬롯보다 레벨이 높으면, 주문 시전 능력치*[참고: 버그]*로 [판정](../../core-rules/abilities.md)을 해야 막을 수 있습니다. 판정의 난이도는 10에 반격하려는 주문의 레벨을 더한 값입니다.

이 주문은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있습니다.

## 속성

- **비용**: [반응](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)

## 상위 레벨에서

주문 반격을 상위 시전하면 더 높은 레벨의 주문을 판정 없이 반격할 수 있다.

## 기술 정보

UID

`Target_Counterspell`

주문 플래그

[IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 반응: 주문 반격

주문 반격 (반응 + 3레벨 주문 슬롯)

주문이 시전되는 것을 막습니다. 그 주문이 주문 반격에 사용한 [주문 슬롯](../spells.md)보다 레벨이 높으면, 막기 위해 굴림을 해야 합니다.

- 묻기
- UID `Interrupt_Counterspell`

## 습득 방법

클래스:

- 클래스 레벨 5: [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [방해의 지팡이](../../equipment/weapons/staff-of-interruption.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [주문 반격 두루마리](https://bg3.wiki/wiki/Scroll_of_Counterspell)는 서드파티 도구 없이는 얻을 수 없다.

## 비고

- 주문 반격이 실패하더라도 [방호술 학파](../../classes/subclasses/abjuration-school.md) 위저드의 [비전 보호막](../../features/passive/arcane-ward.md)은 충전된다.
- 두루마리가 주문 반격에 성공적으로 막혀도 그 두루마리는 소모되지 않는다.
- 주문 반격은 주문 반격으로 막을 수 없다

## 버그

- 더 높은 레벨의 주문에 주문 반격을 시도할 때, 툴팁에 적힌 주문 시전 능력치 수정치가 아니라 주문 반격 시전자의 [지능](../../core-rules/abilities/intelligence.md) 수정치가 사용된다.[1]
- 성공이나 실패에 따라 숨겨진 주문 반격이 추가로 시전되는 방식 때문에, 사용한 주문 레벨과 관계없이 비전 보호막은 충전을 3까지만 얻을 수 있다.

## 각주

1. ↑ `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`에 있는 `TryCounterspellHigherLevel(level)`의 정의에서 확인.
