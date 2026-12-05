---
id: grasp-essence
title_en: Grasp Essence
title_ko: 정수 움켜쥐기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Grasp_Essence
source_revision: 446803
source_lastmod: '2026-11-28T13:55:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Bugs
- Conditions
uids:
- MAG_SOUL_CATCHING
- MAG_SOUL_CATCHING
- Interrupt_Legendary_SoulCatching_Attack
- Interrupt_Legendary_SoulCatching_SavingThrow
---

# 정수 움켜쥐기 (Grasp Essence)

**정수 움켜쥐기**

- 비무장 공격으로 크리처를 명중시키면 [생명력](../core-rules/hit-points.md) 10을 회복하거나, 자신의 다음 턴이 끝나기 전까지 [명중 굴림](../core-rules/attacks.md) 또는 [내성 굴림](../core-rules/saving-throws.md)에 [이점](../core-rules/advantage.md)을 얻는 것을 선택할 수 있다.

## 기술 정보

UID

`MAG_SOUL_CATCHING`

[중첩 ID](../core-rules/conditions.md): `MAG_SOUL_CATCHING`

[중첩 우선순위](../core-rules/conditions.md): 1

## 부여:

- **[영혼 올가미: 치유](../features/actions/soul-snare-heal.md)**: 영혼을 붙잡아 [생명력](../core-rules/hit-points.md) 10을 치유한다. (재충전: 턴마다.)

## 반응: 영혼 포획의 은혜

[영혼 포획의 은혜](../features/actions/soul-catching-boon.md)

다음 [명중 굴림](../core-rules/attacks.md)에 +5 보너스를 얻는다.

- 재충전: 턴마다
- 묻기
- UID `Interrupt_Legendary_SoulCatching_Attack`

## 반응: 영혼 포획의 기량

[영혼 포획의 기량](../features/actions/soul-catching-prowess.md)

다음 [내성 굴림](../core-rules/saving-throws.md)에 +5 보너스를 얻는다.

- 재충전: 턴마다
- 묻기
- UID `Interrupt_Legendary_SoulCatching_SavingThrow`

## 비고

- 생명력 10 치유를 사용하거나 이 상태가 부여하는 두 반응 중 하나를 사용하는 즉시 정수 움켜쥐기를 잃는다.
- 정수 움켜쥐기는 턴당 한 번까지만 얻을 수 있다.

## 버그

- 코딩 오류로 인해, 착용자가 임시 생명력이 없는 상태에서 피해를 받으면 정수 움켜쥐기가 제거된다.

## 정수 움켜쥐기의 출처

- [영혼 포획](../features/passive/soul-catching.md)
