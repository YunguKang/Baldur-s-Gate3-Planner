---
id: hunters-mark
title_en: Hunter's Mark
title_ko: 사냥꾼의 표식
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hunter's_Mark
source_revision: 380615
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Divination spells
- Bonus actions
- Recastable spells
uids:
- Target_HuntersMark
properties:
  Cost: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': 1d6 Weapon (Per weapon attack)
  Details:
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 사냥꾼의 표식 (Hunter's Mark)

**사냥꾼의 표식**은 [1레벨 예지술 주문](../spells.md)이다. 주문시전자는 크리처 하나를 사냥감으로 표시해, 대상이 된 크리처에게 추가 [무기](../../equipment/weapons/weapons.md) 피해를 줄 수 있다.

## 설명

크리처 하나를 사냥감으로 표시해, 무기 공격으로 맞힐 때마다 1d6 [무기](../../equipment/weapons/weapons.md) 피해를 추가로 줍니다.

주문이 끝나기 전에 대상이 죽으면, [사냥꾼의 표식 재적용](https://bg3.wiki/wiki/Reapply_Hunter's_Mark)을 사용해 새로운 크리처를 표시할 수 있습니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 1~6**: 1d6 [무기](../../equipment/weapons/weapons.md) (무기 공격마다)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_HuntersMark`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [사냥꾼의 표식 재적용](https://bg3.wiki/wiki/Reapply_Hunter's_Mark)

## 상태: 사냥꾼의 표식 사냥감

**[사냥꾼의 표식 사냥감](../../conditions/hunters-mark-quarry.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md)까지

- 주문시전자가 무기 공격으로 맞히면, 영향을 받는 개체는 1d6 [무기](../../equipment/weapons/weapons.md) 피해를 추가로 받는다.

## 상태: 사냥 완료

**[사냥 완료](https://bg3.wiki/wiki/Hunt_Completed)**

- 추가 행동을 사용해 사냥꾼의 표식을 다른 대상에게 재적용할 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 2: [레인저](../../classes/ranger.md)
- 클래스 레벨 3: [복수의 맹세](../../classes/subclasses/oath-of-vengeance.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [그림스컬 투구](../../equipment/headwear/grymskull-helm.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [사냥용 단궁](../../equipment/weapons/hunting-shortbow.md) (재충전: [긴 휴식](../../core-rules/resting.md))

사용하는 크리처: [매력의 파수꾼](https://bg3.wiki/wiki/Charismatic_Sentinel), [간드렐](../../creatures/gandrel.md), [도미니카 아르세츠](https://bg3.wiki/wiki/Dominica_Arsetz), [드라르](https://bg3.wiki/wiki/Drar), [엘리카](https://bg3.wiki/wiki/Ellyka), [퍼피 퍼퍼스](https://bg3.wiki/wiki/Fuffi_Fuffers), [제랄두스](../../creatures/geraldus.md), [그런드릴](https://bg3.wiki/wiki/Grundril), [홀빅](https://bg3.wiki/wiki/Holvik), [칼다니](https://bg3.wiki/wiki/Kaldani), [섀터실드 경의 수행원](https://bg3.wiki/wiki/Lord_Shattershield's_Attendant), [마누스](https://bg3.wiki/wiki/Manus), [머매스](https://bg3.wiki/wiki/Murmath), [늙은 플레이크아이즈](https://bg3.wiki/wiki/Old_Flake-Eyes), [라히르](https://bg3.wiki/wiki/Rahir), [트린](https://bg3.wiki/wiki/Trynn)

## 비고

- [야수 조련사](../../classes/subclasses/beast-master.md)의 [야수 동료](../../features/actions/rangers-companion.md)와 [무리지기](../../classes/subclasses/swarmkeeper.md)의 [모여든 무리](../../classes/subclasses/swarmkeeper.md)는 각각 [사냥감의 냄새](../../features/passive/preys-scent.md)와 [사냥감의 냄새 (무리지기)](../../features/passive/preys-scent-swarmkeeper.md)라는 지속 효과 특성을 가지고 있어, 자신의 레인저가 이 주문을 시전하면 이들의 피해도 함께 늘어난다.
  - 그 밖의 경우에는 시전자만 추가 무기 피해의 효과를 받는다.
- 이 주문이 주는 피해는 주문 피해보다는 [암습](../../disambiguation/sneak-attack-disambiguation.md)에 가깝게 작동한다. 따라서 [주문 불꽃 지팡이](../../equipment/weapons/the-spellsparkler.md)처럼 주문 피해에 발동하는 효과를 일으키지 않는다.
- *던전 앤 드래곤* 5판과 달리, *발더스 게이트 3*에서 비무장 공격은 "무기 공격"으로 취급되지 않으며 사냥꾼의 표식의 효과를 받지 못한다.
- 사냥꾼의 표식의 라틴어 주문 영창은 **Es Praedae Mei** (*"너는 나의 사냥감이다"*)와 **Mors Certa** (*"확실한 죽음"*)이다.
