---
id: death-saving-throw
title_en: Death saving throw
title_ko: 죽음 내성 굴림
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Death_saving_throw
source_revision: 439193
source_lastmod: '2026-11-28T23:41:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 죽음 내성 굴림 (Death saving throw)

**죽음 내성 굴림**은 [쓰러짐](../conditions/downed.md) 상태의 크리처가 죽지 않기 위해 해야 하는 특수한 종류의 [내성 굴림](https://bg3.wiki/wiki/Saving_throw)이다. 보통 죽음 내성 굴림은 플레이어 캐릭터, [동료](../characters/companions.md), 일부 주요 [NPC](https://bg3.wiki/wiki/Non-Player_Characters)만 한다. 대부분의 적 크리처는 [비살상](https://bg3.wiki/wiki/Non-Lethal_Damage)이 아닌 [피해](damage.md)로 [생명력](hit-points.md)이 0이 되면 그대로 죽는다.

## 죽음 내성 굴림 굴리기

대상이 되는 크리처는 [생명력](hit-points.md)이 0이 되면 의식을 잃고 쓰러짐 상태가 된다. 쓰러진 동안 크리처는 자신의 턴 전체를 사용해 라운드마다 죽음 내성 굴림을 한 번 굴려야 한다.

굴리는 주사위는 d20이고 굴림의 [난이도](dice-rolls.md)는 10이다. 9 이하가 나오면 내성 실패 한 번, 10 이상이 나오면 내성 성공 한 번이 된다. "치명적 실패", 즉 1이 나오면 굴림의 수정치와 관계없이 실패한다.

- 상태에서 오는 내성 굴림 보너스(예: [축복](https://bg3.wiki/wiki/Bless)이나 [보호의 오라](https://bg3.wiki/wiki/Aura_of_Protection))와 죽음 내성 굴림에 명시적으로 더해지는 아이템 보너스(예: [가문의 반지](https://bg3.wiki/wiki/Family_Ring))는 이 굴림에 더해진다.
- [숙련 보너스](https://bg3.wiki/wiki/Proficiency_bonus)는 굴림에 더해지지 *않는다*. 캐릭터는 죽음 내성 굴림에 숙련될 수 없기 때문이다.
- [능력치 수정치](abilities.md)는 굴림에 더해지지 *않는다*. 죽음 내성 굴림은 어떤 [능력치](abilities.md)와도 연결되어 있지 않기 때문이다.
- 핫픽스 #6부터, 아이템에서 오는 일반 내성 굴림 보너스(예: [수호의 방패](https://bg3.wiki/wiki/Safeguard_Shield))는 굴림에 더해지지 *않는다*.

쓰러진 크리처가 총 세 번 실패하면 죽는다. 세 번 실패하기 *전에* 세 번 성공하면 크리처는 여전히 의식은 없지만 **안정** 상태가 되어 더 이상 죽음 내성 굴림을 하지 않아도 된다.

안정된 크리처는 현재의 내성 실패 횟수를 유지한다는 점에 유의한다. 예를 들어 실패 한 번과 성공 세 번인 상태라면, 안정된 상태에서도 두 번 더 실패하면 죽는다. 죽음 내성 굴림 수치는 안정된 크리처를 치유하거나 돕기를 사용하면 초기화된다.

## 쓰러진 크리처 치유하기

쓰러진 동안 언제든 캐릭터가 다른 크리처에게 [돕기](../features/actions/help.md)를 받거나 치유를 받으면 즉시 쓰러짐 상태가 사라진다. 캐릭터는 의식을 되찾고 더 이상 죽음 내성 굴림을 하지 않는다. 다만 치유받은 라운드에는 [추가 행동](resources.md)만 취할 수 있다.

크리처에게 [임시 생명력](hit-points.md)을 부여하는 것은 치유하는 것과 같지 않으며, 쓰러짐 상태를 제거하지 않는다는 점에 유의한다.

## 쓰러진 상태에서 피해 받기

쓰러진 동안 크리처가 원거리 피해(마법이든 무기든)를 받으면 피해가 적용될 때마다 죽음 내성 굴림에 자동으로 한 번 실패한다(예를 들어 [죽음 방비](https://bg3.wiki/wiki/Death_Ward)가 없다면, 따로 명중한 [마법 화살](../spells/level-1/magic-missile.md) 3발은 대상이 내성에 3번 실패하게 하여 즉시 죽게 한다).

쓰러진 대상에 대한 치명타는 내성 실패 2번이 된다. 또한 쓰러진 대상에 대한 근접 공격은 항상 치명타다.

## 죽은 자 되살리기

[사망](../conditions/dead.md)한 크리처는 일반적인 방법으로는 치유할 수 없지만, 사망한 플레이어 캐릭터와 동료는 다음과 같은 강력한 마법으로 부활시킬 수 있다.

- [소생](../spells/level-3/revivify.md)
- [소생 주문서](../items/consumables/scroll-of-revivify.md)
- [진정한 부활 주문서](https://bg3.wiki/wiki/Scroll_of_True_Resurrection)
- 금화 200으로 [위더스](../creatures/withers.md)의 서비스를 통한 부활
