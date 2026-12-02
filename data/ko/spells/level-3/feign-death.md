---
id: feign-death
title_en: Feign Death
title_ko: 죽음 가장
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Feign_Death
source_revision: 385685
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Spells that can be transcribed
- Actions
uids:
- Target_FeignDeath
properties:
  Cost: Action + Level 3 Spell Slot
  Details: 'Range: 1.5 m (5 ft)'
---

# 죽음 가장 (Feign Death)

**죽음 가장**은 [3레벨 사령술 주문](../spells.md)이다. 주문시전자가 아군을 마법적인 보호의 혼수상태에 빠뜨려 죽은 것처럼 가장하게 할 수 있다.

## 설명

아군을 보호의 혼수상태에 빠뜨린다. 대상은 [정신](../../core-rules/damage-types/psychic.md)을 제외한 모든 피해에 [저항](../../core-rules/resistances.md)을 얻는다. [질병](../../conditions/technical/diseased-status-group.md)과 [독](../../conditions/technical/poisoned-status-group.md)은 더 이상 효과가 없다.

[도움](../../features/actions/help.md)을 받으면 제거된다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 1.5 m (5 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_FeignDeath`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 죽음 가장 중

**[죽음 가장 중](https://bg3.wiki/wiki/Feigning_Death)**

지속 시간: 10턴

- 죽음을 흉내 낼 만큼 깊은 마법적 혼수상태에 빠졌다
- [정신](../../core-rules/damage-types/psychic.md) 피해를 제외한 모든 피해에 [저항](../../core-rules/damage.md)을 얻으며, 질병과 독은 더 이상 효과가 없다
- [도움](../../features/actions/help.md)을 받으면 제거된다

## 습득 방법

클래스:

- 클래스 레벨 5: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [위저드](../../classes/wizard.md)

아이템으로 부여:

- [가사의 장화](../../equipment/footwear/boots-of-apparent-death.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [죽음 가장 두루마리](https://bg3.wiki/wiki/Scroll_of_Feign_Death)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 파티가 범죄를 저질러 경비병이 불려 오면, 범죄를 저지른 파티원에게 죽음 가장을 시전해 심문을 피할 수 있다. 경비병은 대개 주문이 끝나기 전에 떠나며, 파티는 훔친 물건을 모두 가질 수 있다.
- 범죄의 심각도에 따라 다른 파티원도 심문을 받아 매력 판정을 굴려야 할 수 있다. 이를 고려하면 **죽음 가장**은 [소매치기](../../core-rules/skills/sleight-of-hand.md) 같은 가벼운 범죄에 쓰거나, 더 심각한 범죄라면 다른 파티원이 근처에 전혀 없을 때 쓰는 것이 좋다.
- 주문의 설정과 달리, 전투 중인 적은 이 버프가 걸린 대상을 죽은 것으로 취급하지 않을 수 있으며 대개 계속 공격한다. 따라서 전투를 초기화하거나 전투에서 벗어나는 데에는 쓸 수 없다.
- 패치 7 이전에는 아군 NPC(마우스를 올리면 녹색 윤곽선으로 표시됨)에게 죽음 가장을 거는 것이 적대 행위로 취급되지 않았고, 대상이나 근처 NPC의 반감을 사지도 않았다. 또한 [죽음 가장 중](https://bg3.wiki/wiki/Feigning_Death) 효과를 받는 NPC에게서 [절도](../../core-rules/stealing.md)를 해도, 다른 NPC가 범죄를 목격하지 않고 대상 NPC가 깨어난 뒤 물건이 없어진 것을 알아차리지 못하면 적대 상태가 되지 않았다. 다만 소매치기 시도에 실패하면 진행 중이던 소매치기가 종료되어 다음 [턴](../../core-rules/turn-based-mode.md)까지 재개할 수 없었지만, NPC가 깨어나지는 않았다. 이는 [상인](../../core-rules/traders.md)에게 쓸 때 특히 효과적이었다. 그러나 패치 7이 적용된 뒤로는 아군만 죽음 가장의 대상으로 삼을 수 있다.
  - 두루마리로 시전한 죽음 가장에는 이 제한이 패치로 적용되지 않은 것으로 보인다.
