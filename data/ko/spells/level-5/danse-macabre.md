---
id: danse-macabre
title_en: Danse Macabre
title_ko: 죽음의 무도
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Danse_Macabre
source_revision: 439295
source_lastmod: '2026-11-28T13:24:36Z'
retrieved: '2026-12-01'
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
- Target_CursedTome_WakeTheDead
properties:
  Cost: Action
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Long rest'
---

# 죽음의 무도 (Danse Macabre)

**죽음의 무도**는 [5레벨 사령술 주문](../spells.md)이다. 시전자를 위해 싸우는, 조종할 수 없는 [구울](https://bg3.wiki/wiki/Ghoul_(Danse_Macabre)) 4마리를 소환한다.

## 설명

당신 곁에서 싸우는 구울 4마리를 만든다.*[참고 사항 참조]*

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - 재충전: [긴 휴식](../../core-rules/resting.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_CursedTome_WakeTheDead`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 구울 (죽음의 무도)

| [근력](../../core-rules/abilities/strength.md) **16** (+3) | [민첩](../../core-rules/abilities/dexterity.md) **17** (+3) | [건강](../../core-rules/abilities/constitution.md) **10** | [지능](../../core-rules/abilities/intelligence.md) **11** | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **8** (-1) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | [긴 휴식](../../core-rules/resting.md) 전까지 | [긴 휴식](../../core-rules/resting.md) 전까지 | [긴 휴식](../../core-rules/resting.md) 전까지 |
| 생명력 | 생명력 | 생명력 | 20 | 20 | 20 |
| 방어력 | 방어력 | 방어력 | 17 | 17 | 17 |

- **[발톱](https://bg3.wiki/wiki/Claws_(Danse_Macabre)) (행동)**: 치명적인 발톱을 휘둘러 대상을 [마비](../../conditions/paralysed.md)시킬 수 있다.

- **[죽음의 폭발](https://bg3.wiki/wiki/Death_Burst_(Ghoul))**: 폭발해 3 m (10 ft) 안의 모든 크리처에게 6d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 준다.

- **[포식](https://bg3.wiki/wiki/Devour_(Animate_Dead_Ghoul)) (행동)**: 쓰러졌거나 넘어졌거나 수면 중인 대상을 물어 3d10 + 근력 수정치의 [참격](../../core-rules/damage-types/slashing.md) 피해를 준다. 그만큼 생명력을 회복한다.

## 습득 방법

아이템으로 부여:

- [세이의 사령술](../../items/books/necromancy-of-thay.md)

## 비고

- 이 주문은 [3막](../../quests/acts/act-three.md)에서 퀘스트 [고대의 책 해독](../../quests/unlock-the-ancient-tome.md)을 완료해야만 얻을 수 있다. 이 퀘스트를 완료하면 [세이의 사령술](../../items/books/necromancy-of-thay.md)의 비밀이 완전히 풀린다.
- [사령술 학파](../../classes/subclasses/necromancy-school.md)의 특성 [언데드 노예: 추가 언데드](../../features/passive/undead-thralls-additional-undead.md)와 [언데드 노예: 더 나은 소환수](../../features/passive/undead-thralls-better-summons.md)는 죽음의 무도에 적용된다. 이 특성들이 있으면 생명력과 피해가 더 높은 구울을 최대 5마리까지 소환할 수 있다.
- [망자 조종: 구울 무리](https://bg3.wiki/wiki/Animate_Dead:_Ghoul_Pack)(또는 다른 망자 조종 주문)와 달리 이 주문은 시전하는 데 시체가 필요 없다.
- 이 주문으로 소환된 [구울](https://bg3.wiki/wiki/Ghoul_(Danse_Macabre))은:
  - 죽으면 [죽음의 폭발](https://bg3.wiki/wiki/Death_Burst_(Ghoul))로 폭발해 [사령](../../core-rules/damage-types/necrotic.md) 범위 피해를 준다. 이는 연쇄 반응으로 다른 구울을 파괴할 수 있고 근처의 파티원에게도 피해를 줄 수 있다.
  - [악마 영혼의 광기](../../conditions/demonspirit-madness.md)에 면역이다. 따라서 소환자가 [어비스의 손짓](https://bg3.wiki/wiki/Abyss_Beckoners)을 착용했을 때 지혜 내성 굴림에 실패해 미쳐 버리는 일이 없다.
  - 플레이어가 조종할 수 없다. 구울은 각자 우선권을 굴리므로, 굴림 결과가 다르거나 다른 캐릭터(파티원과 적 모두)가 사이에 끼면 우선권 순서에서 서로 다른 위치로 흩어질 수 있다.
  - 각자의 우선권 굴림 결과가 다른 턴이 끼어들지 않고 연속으로 묶였을 때만 동시에 행동한다.
  - 우선권 순서에서 파티원 사이에 끼어들 수 있다. 이렇게 되면 구울의 앞뒤에 있는 파티원끼리 턴을 바꿀 수 없다(예: 플레이어 캐릭터 / 게일 / 구울 / 섀도하트 순서이면 섀도하트가 게일보다 먼저 [물 생성](../level-1/create-water.md)을 시전할 수 없다). 활성 파티원이 (예컨대 높은 [민첩](../../core-rules/abilities/dexterity.md) 및/또는 [경계](../../feats/feats.md) 재주로) 대개 먼저 행동하는 편이 아니라면, 이는 죽음의 무도를 쓸 때 큰 단점이 될 수 있다.
  - 게임이 조종하는 개체를 전장에 최대 5개까지 추가해 전투 라운드의 전체 소요 시간을 늘린다. 다만 소환된 구울이 모두 연달아 묶이면 속도가 다소 빨라진다.
  - [의식 불명](../../conditions/knocked-out.md)인 대상을 0 피해로 계속 공격하며, 대상이 의식 불명인 동안에는 대상을 바꾸지 않는다.
- 죽음의 무도의 영창은 **Surgē**로, *"일어나라!"*라는 뜻의 라틴어 명령이다.

## 버그

- 툴팁에는 [5레벨 주문 슬롯](../spells.md)을 소모한다고 잘못 적혀 있다.
