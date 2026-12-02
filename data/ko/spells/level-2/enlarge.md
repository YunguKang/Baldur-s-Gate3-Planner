---
id: enlarge
title_en: Enlarge
title_ko: 확대
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Enlarge
source_revision: 445134
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Actions
- Bugs
uids:
- Target_Enlarge
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - Concentration
---

# 확대 (Enlarge)

> 참고: [확대 (두에르가)](../level-0/enlarge-duergar.md)

**확대**는 [2레벨 변환술 주문](../spells.md)이다. 주문시전자가 크리처의 몸 크기를 키울 수 있게 해 준다. 영향을 받은 크리처는 무기로 더 큰 피해를 주고 [근력](../../core-rules/abilities/strength.md) [판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

## 설명

크리처를 더 크게 만듭니다.

대상의 무기는 **1d4**의 추가 피해를 줍니다. 대상은 [근력](../../core-rules/abilities/strength.md) [판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Enlarge`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 확대

**[확대](https://bg3.wiki/wiki/Enlarged)**

지속 시간: 10턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [크기](../../core-rules/creature-size.md)가 커진다.
- 무기 공격이 **1d4**의 피해를 더 준다. [근력](../../core-rules/abilities/strength.md) [판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[확대/축소](enlarge-reduce.md)

## 비고

- [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)은 파티원이 아닌 대상에게 주문을 시전할 때에만 적용된다.
- [두에르가](../../races/dwarf.md)가 종족 능력으로 이 주문을 시전할 때에는 [긴 휴식](../../core-rules/resting.md)마다 한 번만 시전할 수 있지만, [패치 3](../../meta/patch-notes.md)부터는 [집중](../../core-rules/concentration.md)이 필요하지 않다.
- 확대는 대상 크리처의 [크기](https://bg3.wiki/wiki/Creature_Size)를 한 단계 위 범주로 올린다. 예를 들어 [중형](../../core-rules/creature-size.md) 크리처는 [대형](https://bg3.wiki/wiki/Large)이 된다. 크리처 모델의 배율도 33% 커진다.
- 확대 상태인 크리처는 훨씬 무거운 물체를 [밀치기](../../features/actions/shove.md) 수 있다. 자세한 내용은 [최대 밀치기 무게](../../features/actions/shove.md)를 참조.
- 반면 확대는 [던지거나](../../features/actions/throw.md) [임기응변 근접 무기](../../features/actions/improvised-melee-weapon.md)로 휘두를 수 있는 물체의 무게에는 영향을 주지 않는다.
- 확대는 대상 크리처의 무게도 원래 무게의 2.35배로 늘린다. 새 무게가 새 크기 범주의 최소 무게(예: [대형](https://bg3.wiki/wiki/Large)이 되었다면 200 kg)보다 낮으면, 무게는 그 범주의 최솟값으로 설정된다. 자세한 내용은 [크리처 크기](https://bg3.wiki/wiki/Creature_Size)를 참조.
- 확대의 주문 영창은 *Gigans*("거인")와 *Extende*("늘어나라")이다.

## 버그

- 상태 설명에는 언급되어 있지 않지만, 비무장 공격도 확대의 영향을 받는다. 단, 야생 변신으로 변신한 상태에서 하는 비무장 공격은 영향을 받지 않는다.
