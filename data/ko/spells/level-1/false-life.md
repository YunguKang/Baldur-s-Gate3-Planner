---
id: false-life
title_en: False Life
title_ko: 거짓 생명
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/False_Life
source_revision: 376696
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 1 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Temporary HP
uids:
- Shout_FalseLife
properties:
  Cost: Action + Level 1 Spell Slot
  Details: 'Range: Self'
---

# 거짓 생명 (False Life)

**거짓 생명**은 [1레벨 사령술 주문](../spells.md)이다. 주문시전자가 [임시 생명력](../../core-rules/hit-points.md)을 얻을 수 있게 해 준다.

## 설명

사령술로 만든 생명의 모조품으로 자신을 강화해 [임시 생명력](../../core-rules/hit-points.md) 7을 얻습니다.

임시 생명력은 한 가지 출처에서만 얻을 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 1레벨을 넘는 주문 슬롯 레벨마다 [임시 생명력](../../core-rules/hit-points.md) 5를 추가로 얻는다.

## 기술 정보

UID

`Shout_FalseLife`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 거짓 생명

**[거짓 생명](https://bg3.wiki/wiki/False_Life_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- [임시 생명력](../../core-rules/hit-points.md) 7을 얻고, 1레벨을 넘는 주문 슬롯 레벨마다 5를 추가로 얻는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- 2레벨 이상에서 [섬뜩한 영창](../../features/other/eldritch-invocation.md) [악마의 활력](../../features/passive/fiendish-vigour.md)을 선택한 [워락](../../classes/warlock.md)에게도 부여된다. 이렇게 얻은 경우 주문을 자유 사용으로 시전할 수 있고 [주문 슬롯](../spells.md)을 소모하지 않는다.
- [위저드](../../classes/wizard.md)는 [거짓 생명 두루마리](https://bg3.wiki/wiki/Scroll_of_False_Life)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 위저드가 자신에게 거짓 생명을 시전했다면 이 주문을 계속 [준비된](../spells.md) 상태로 두어야 한다. 준비된 주문 목록에서 빼면 적용된 보너스가 즉시 사라진다. 위저드의 주문책에 [필사](../../core-rules/transcribing-scrolls.md)하지 않고 [두루마리](https://bg3.wiki/wiki/Scroll_of_False_Life)를 직접 사용해 적용했다면 시전자가 주문을 준비해 둘 필요가 없다.
- 거짓 생명의 주문 영창은 **Dum Vita Est, Spes Est**로, 라틴어로 *"생명이 있는 한 희망이 있다"*라는 뜻이다.
