---
id: animate-dead-ghoul
title_en: 'Animate Dead: Ghoul'
title_ko: '망자 조종: 구울'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Animate_Dead:_Ghoul
source_revision: 382517
source_lastmod: '2026-11-28T13:26:34Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 5 Spells
- Necromancy spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_AnimateDead_Ghoul
properties:
  Cost: Action + Level 5 Spell Slot
  Details: 'Range: 3 m (10 ft)'
---

# 망자 조종: 구울 (Animate Dead: Ghoul)

**망자 조종: 구울**은 [5레벨 사령술 주문](https://bg3.wiki/wiki/Spells)이다. 주문시전자가 시체를 되살려 [구울 (망자 조종)](https://bg3.wiki/wiki/Ghoul_(Animate_Dead))을 만들 수 있게 해 준다. 시체가 필요하며 긴 휴식 전까지 지속된다.

## 설명

근접 전투에 특화된 구울을 만듭니다.

대상은 중형 또는 소형 시체여야 합니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action) + [5레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)
- **세부 정보**: 사거리: 3 m (10 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_AnimateDead_Ghoul`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 구울 (망자 조종)

| [근력](https://bg3.wiki/wiki/Strength) **16** (+3) | [민첩](https://bg3.wiki/wiki/Dexterity) **17** (+3) | [건강](https://bg3.wiki/wiki/Constitution) **10** | [지능](https://bg3.wiki/wiki/Intelligence) **11** | [지혜](https://bg3.wiki/wiki/Wisdom) **10** | [매력](https://bg3.wiki/wiki/Charisma) **8** (-1) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | [긴 휴식](https://bg3.wiki/wiki/Long_rest) 전까지 | [긴 휴식](https://bg3.wiki/wiki/Long_rest) 전까지 | [긴 휴식](https://bg3.wiki/wiki/Long_rest) 전까지 |
| 생명력 | 생명력 | 생명력 | 35 | 35 | 35 |
| 방어력 | 방어력 | 방어력 | 17 | 17 | 17 |

- **[발톱](https://bg3.wiki/wiki/Claws_(Animate_Dead_Ghoul)) (행동)**: 치명적인 발톱을 휘둘러 대상을 [마비](https://bg3.wiki/wiki/Paralysed_(Condition))시킬 수 있습니다.

- **[포식](https://bg3.wiki/wiki/Devour_(Animate_Dead_Ghoul)) (행동)**: 쓰러지거나 넘어짐 또는 수면 상태인 대상을 물어 3d10 + 근력 수정치의 [참격](https://bg3.wiki/wiki/Slashing) 피해를 줍니다. 준 피해만큼 생명력을 치유합니다.

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[망자 조종](https://bg3.wiki/wiki/Animate_Dead)

## 버그

- 코딩 오류로 인해, [언데드 노예: 더 나은 소환수](https://bg3.wiki/wiki/Undead_Thralls:_Better_Summons)를 가진 [사령술 학파](https://bg3.wiki/wiki/Necromancy_School) 위저드가 [회복의 독기](https://bg3.wiki/wiki/Rejuvenating_Miasma)의 영향을 받는 동안 소환한 구울은 시체를 대상으로 지정하지 않으면 스폰되지 않으며, 망자 조종 시전에 쓴 주문 슬롯이 낭비된다.
