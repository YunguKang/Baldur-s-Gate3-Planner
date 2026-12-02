---
id: shillelagh
title_en: Shillelagh
title_ko: 실레일리
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Shillelagh
source_revision: 433517
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Transmutation spells
- Bonus actions
uids:
- Shout_Shillelagh
properties:
  Cost: Bonus Action
  Details: 'Range: Self'
---

# 실레일리 (Shillelagh)

**실레일리**는 [소마법 (변환술)](../spells.md)이다. 시전자의 무기에 자연의 힘을 불어넣는다.

## 설명

육척봉 또는 곤봉 필요.

[육척봉](../../equipment/other/quarterstaves.md)이나 [곤봉](../../equipment/other/clubs.md)이 마법 무기가 된다. 1d8 + [주문 시전 수정치](../spells.md) [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 주고, [명중 굴림](../../core-rules/attacks.md)에 [주문 시전 능력치](../spells.md)를 사용한다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 자신

## 기술 정보

UID

`Shout_Shillelagh`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 실레일리

**[실레일리](https://bg3.wiki/wiki/Shillelagh_(condition))**

지속 시간: 10턴

크리처의 무기가 마법 무기가 되어 1d8 [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 준다. [명중 굴림](../../core-rules/attacks.md)에는 사용자의 [주문 시전 수정치](../spells.md)를 사용한다.

## 습득 방법

클래스:

- 클래스 레벨 1: [드루이드](../../classes/druid.md), [자연 권역](../../classes/subclasses/nature-domain.md) (권역 주문)

재주로 부여: [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 툴팁의 설명은 오해의 소지가 있지만, 실레일리가 걸린 무기는 드루이드나 자연 클레릭으로 배웠든 [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)로 배웠든 [명중 굴림](../../core-rules/attacks.md)과 [피해 굴림](../../core-rules/damage.md) 모두에서 근력 대신 가장 높은 [주문 시전 수정치](../spells.md)를 사용한다.
- 가장 높은 주문 시전 능력치를 사용하므로, 실레일리는 멀티클래스에서 예상하지 못한 부수 효과를 낼 수 있다. 예를 들어 드루이드 11 / 위저드 1은 공격에 지능과 지혜 중 높은 쪽을 사용하며, 이전에 알려진 것처럼 항상 지능을 쓰는 것은 아니다.
  - [파이터](../../classes/fighter.md) 레벨만 있는 캐릭터가 마법 입문자: 드루이드로 실레일리를 얻으면, 이 클래스가 쓸 수 있는 다른 주문 시전 능력치가 없으므로 항상 지능을 사용한다. 이 캐릭터가 이후 다른 주문 시전 능력치를 쓰는 클래스(예: 매력을 쓰는 [바바리안](../../classes/barbarian.md))의 레벨을 올리면 그 새 주문 시전 능력치를 사용하게 된다.
- [지옥의 레이피어](../../equipment/weapons/infernal-rapier.md)나 [숲의 시미터](../../equipment/weapons/sylvan-scimitar.md)와 같은 효과를 내지만, 플레이어가 고른 [육척봉](../../equipment/other/quarterstaves.md)이나 [곤봉](../../equipment/other/clubs.md)에 적용된다.
- 평범한 [횃불](../../equipment/weapons/torch.md)은 게임 초반에 가장 강한 무기 중 하나다. 실레일리로 마법 부여하면 1d8 + [주문 시전 수정치](../spells.md) [타격](../../core-rules/damage-types/bludgeoning.md) + 1d4 [화염](../../core-rules/damage-types/fire.md) 피해를 주기 때문이다.
- [무술: 날렵한 공격](../../features/passive/martial-arts-dextrous-attacks.md)은 실레일리보다 우선하여, 지혜가 더 높아도 공격에 민첩 수정치를 쓰게 한다.
- 마법 부여된 무기는 장착 해제할 수 있지만, [던지거나](../../features/actions/throw.md) 다른 방법으로 소지품에서 뺄 수는 없다.
- [철덩굴 방패](https://bg3.wiki/wiki/Ironvine_Shield)는 이 주문이 걸린 무기를 든 채로 사용자가 근접 공격에 맞으면 반격 피해 효과를 낸다.
- [철목 곤봉](../../equipment/weapons/ironwood-club.md)에 실레일리를 시전하면 [철목의 조화](../../conditions/ironwood-harmony.md)를 통해 1d4 [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 추가로 준다.
- 실레일리의 주문 영창은 [화염 검](../level-2/flame-blade.md)과 같은 두 가지다. **Canto Te**는 라틴어로 *"너에게 마법을 건다"*, **Para Bellum**은 라틴어로 *"전쟁을 준비하라"*라는 뜻이다.
