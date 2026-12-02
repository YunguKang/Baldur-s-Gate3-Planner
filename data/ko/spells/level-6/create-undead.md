---
id: create-undead
title_en: Create Undead
title_ko: 언데드 생성
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Create_Undead
source_revision: 414571
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Necromancy spells
- Actions
- Summoning actions
- Sources of Slashing damage
- Sources of Bludgeoning damage
- Sources of Necrotic damage
uids:
- Target_CreateUndead
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - 'Range: 3 m (10 ft)'
  - 'Targets: Small or Medium corpse'
---

# 언데드 생성 (Create Undead)

**언데드 생성**은 [6레벨 사령술 주문](../spells.md)이다. 주문시전자가 시체를 움직여 언데드 하인을 만들 수 있게 해 준다.

## 설명

시체를 당신 곁에서 싸우는 흉측한 미라로 만듭니다.

대상은 중형 또는 소형 시체여야 합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 3 m (10 ft)
  - 대상: 소형 또는 중형 시체

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Target_CreateUndead`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 미라 (언데드 생성)

| [근력](../../core-rules/abilities/strength.md) **16** (+3) | [민첩](../../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../../core-rules/abilities/constitution.md) **15** (+2) | [지능](../../core-rules/abilities/intelligence.md) **6** (-2) | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **12** (+1) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | [긴 휴식](../../core-rules/resting.md) 전까지 | [긴 휴식](../../core-rules/resting.md) 전까지 | [긴 휴식](../../core-rules/resting.md) 전까지 |
| 생명력 | 생명력 | 생명력 | 93 | 93 | 93 |
| 방어력 | 방어력 | 방어력 | 18 | 18 | 18 |

- **[무시무시한 응시](https://bg3.wiki/wiki/Dreadful_Glare) (행동)**: 불길한 시선을 대상에게 고정해 [공포 유발](../../conditions/frightened.md) 효과를 겁니다. (재충전: 턴마다.)

- **[다중 공격](https://bg3.wiki/wiki/Multiattack_(Mummy)) (행동)**: [공포](../../conditions/frightened.md) 상태인 대상에게 여러 번 공격합니다. 공격마다 2d6 [타격](../../core-rules/damage-types/bludgeoning.md) 피해와 3d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 줍니다. (재충전: 턴마다.)

- **[부패의 주먹](https://bg3.wiki/wiki/Rotting_Fist) (행동)**: 적에게 주먹을 꽂아 넣어 [미라 부패](https://bg3.wiki/wiki/Mummy_Rot_(Condition))에 걸리게 할 수도 있습니다.

## 습득 방법

클래스:

- 클래스 레벨 11: [클레릭](../../classes/cleric.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)

아이템으로 부여:

- [납골당 군주의 반지](../../equipment/rings/crypt-lord-ring.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 시전자가 이 주문의 준비를 해제해도 소환된 언데드는 남는다.
