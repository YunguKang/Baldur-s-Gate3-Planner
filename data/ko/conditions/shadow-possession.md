---
id: shadow-possession
title_en: Shadow Possession
title_ko: 그림자 빙의
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Shadow_Possession
source_revision: 445303
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_DEATH_DO_SHADOW_POSSESION
- CROWN_OF_MADNESS
---

# 그림자 빙의 (Shadow Possession)

**그림자 빙의**

- 영향받은 개체는 광분한 그림자에 빙의되어 가장 가까운 크리처를 공격한다. 이 개체의 무기 공격은 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다.

[저주](technical/cursed-status-group.md)

## 기술 정보

UID

`MAG_DEATH_DO_SHADOW_POSSESION`

[중첩 ID](../core-rules/conditions.md): `CROWN_OF_MADNESS`

[상태 그룹](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md), [SG_Mad](technical/sg-mad.md), [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed), [SG_Possessed](https://bg3.wiki/wiki/SG_Possessed)

[추가 속성](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, AI는 예상치 못한 방식으로 행동할 수 있다.

## 버그

- 부활하면 이 상태는 영향받은 캐릭터가 매 턴 (아군이든 적이든) 가장 가까운 크리처를 공격하게 *해야 한다*. 그러나 착용자가 [쓰러짐](downed.md) 상태에서 벗어나는 즉시 제거된다.

## 그림자 빙의의 출처

- [죽음이 우리를 갈라놓은 뒤에도](../features/passive/after-death-do-us-part-passive-feature.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `CROWN_OF_MADNESS`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [광폭화](berserk-condition.md) | • 광란의 분노가 영향받은 개체의 살을 뒤흔든다. 이 개체의 [다중 공격](../features/actions/multiattack-flesh.md)은 각각 1d8 [타격](../core-rules/damage-types/bludgeoning.md) 피해를 추가로 주고 대상을 [넘어짐](prone.md) 상태로 만든다<br>• 또한 참격, 관통, 타격 피해에 [저항](../core-rules/resistances.md)을 얻고 근력 [판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 받는다.<br>• 영향받은 개체가 생명력을 모두 회복하면 이 광분은 끝난다. |
| [광기의 왕관](crown-of-madness-condition.md) | • 마법적인 광기에 사로잡혔다. 주문시전자를 제외한 가장 가까운 크리처를 공격한다. |
| 그림자 빙의 | • 영향받은 개체는 광분한 그림자에 빙의되어 가장 가까운 크리처를 공격한다. 이 개체의 무기 공격은 1d4 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다. |
