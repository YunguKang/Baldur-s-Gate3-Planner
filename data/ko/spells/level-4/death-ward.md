---
id: death-ward
title_en: Death Ward
title_ko: 죽음 방비
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Death_Ward
source_revision: 405886
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_DeathWard
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# 죽음 방비 (Death Ward)

**죽음 방비**는 [4레벨 방호술 주문](../spells.md)이다. 주문시전자가 대상이 죽는 것을 막을 수 있다.

## 설명

크리처를 죽음으로부터 보호한다. 다음번에 피해로 [생명력](../../core-rules/hit-points.md)이 0이 될 상황에서, 대상은 생명력 1을 남기고 의식을 유지한다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**: 근접: 1.5 m (5 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_DeathWard`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 죽음 방비

**[죽음 방비](https://bg3.wiki/wiki/Death_Ward_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 다음번에 피해로 영향을 받은 개체의 [생명력](../../core-rules/hit-points.md)이 0이 될 상황에서, 개체는 생명력 1을 남기고 의식을 유지한다.

## 습득 방법

클래스:

- 클래스 레벨 7: [클레릭](../../classes/cleric.md), [생명 권역](../../classes/subclasses/life-domain.md) (권역 주문), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

## 비고

- 시전자를 파티에서 내보내도 상태는 제거되지 않는다.
- 영향을 받은 크리처가 [마법 화살](../level-1/magic-missile.md) 같은 주문에 맞아 한 주문으로 여러 번 공격받을 때, 1번째 공격이 죽음 방비가 활성화된 크리처를 [쓰러짐](../../conditions/downed.md) 상태로 만들기에 충분했다면, 2번째 공격은 죽음 방비가 발동하기 전에 적용되는 것으로 보인다. 즉 공격 2번 뒤에 크리처는 죽음 방비를 잃지만 생명력 1HP로 남는다.
  - 처음 공격이 3번 적용되는 것이면 크리처는 2번째 공격에 쓰러지고 3번째 공격에 다시 맞아 실제로 죽는다.
  - 죽음 방비가 걸린 파티원의 경우 실제로 죽으려면 공격을 6번 받아야 한다. 방비를 깨는 데 2번, 쓰러지는 데 1번, 죽음 내성 3번을 실패하는 데 3번이다. 이 효과는 [작열 광선](../level-2/scorching-ray.md)과 [섬뜩한 파동](../level-0/eldritch-blast.md)처럼 여러 번 적용되는 공격 전부에 해당하는 것으로 보인다.
- [클레릭](../../classes/cleric.md)이 시전한 경우 이 주문은 [준비 태세](../spells.md)로 유지해야 한다. 시전자의 준비된 주문 목록에서 죽음 방비를 빼면 시전자가 죽음 방비를 걸어 준 모든 파티원에게서 상태가 제거된다.
- 크리처가 자기 턴에 쓰러지면, 죽음 방비로 되살아난 뒤 모든 행동이 회복된다.
- 죽음 방비는 밀쳐지거나 던져지거나 그 밖의 방식으로 강제로 협곡에 떨어지는 것까지 막아 주지는 않는다.
- 죽음 방비는 [바알의 칙령](https://bg3.wiki/wiki/Bhaal's_Edict)으로부터 파티원을 보호하지 않는다.
- 죽음 방비의 영창은 **Quod Dico Face**로, 라틴어로 *"내가 말하는 대로 하라"*라는 뜻이다.

## 버그

- 죽음 방비는 [생존 본능](https://bg3.wiki/wiki/Survival_Instinct_(condition))을 `Parent` 상태로 사용하므로, 생존 본능이 가진 행동 포인트 회복을 물려받는다. 캐릭터가 자신에게 죽음 방비를 시전하는 식으로 이를 악용할 수 있으며, 한 턴에 여러 번 스스로 쓰러지고 죽음 방비를 재시전할 수 있는 한 행동 포인트를 계속 회복할 수 있다.
