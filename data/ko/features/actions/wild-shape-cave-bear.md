---
id: wild-shape-cave-bear
title_en: 'Wild Shape: Cave Bear'
title_ko: '야생 변신: 동굴곰'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Cave_Bear
source_revision: 448744
source_lastmod: '2026-11-30T10:43:23Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
- Bugs
uids:
- Shout_DEN_Halsin_WildShape_Bear
properties:
  Cost: Bonus Action + Wild Shape Charge
---

# 야생 변신: 동굴곰 (Wild Shape: Cave Bear)

> [야생 변신: 곰](wild-shape-bear.md)과 혼동하지 말 것

**야생 변신: 동굴곰**은 [할신](../../creatures/halsin.md)만 쓸 수 있는 특별한 [야생 변신](wild-shape.md) 형태다.

## 설명

[다중 공격](multiattack-cave-bear-wild-shape.md)을 할 수 있는 동굴곰의 형상을 취합니다. 동굴곰의 시작 생명력은 36이며 드루이드 레벨 2마다 증가합니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [야생 변신 충전](../other/wild-shape-charge.md)

## 상위 레벨에서

생명력은 드루이드 레벨 4, 6, 8, 10, 12에 각각 45, 57, 72, 92, 117로 증가한다.

## 기술 정보

UID

`Shout_DEN_Halsin_WildShape_Bear`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## 상태: 야생 변신: 동굴곰

**[야생 변신: 동굴곰](../../conditions/wild-shape-cave-bear-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md)까지

- 동굴곰으로 야생 변신함

### 크리처: 동굴곰

| [근력](../../core-rules/abilities/strength.md) **20** (+5) | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **16** (+3) |
|---|---|---|
| 생명력 | 생명력 | 30 |
| 방어력 | 방어력 | 10 |
| 크기 | 크기 | 대형 |

- **[발톱](claws-bear.md) (행동)**: 치명적인 발톱을 휘두릅니다.

- **[야생 변신 해제](dismiss-wild-shape.md)**: 야생 변신을 해제하고 원래 모습으로 돌아갑니다.

- **[달빛 치유](lunar-mend.md) (추가 행동 + 1레벨 주문 슬롯)**: 야생 변신 중에 [주문 슬롯](../../spells/spells.md)을 소모해 [생명력](../../core-rules/hit-points.md)을 회복합니다. 주문 슬롯 레벨당 1d8 [생명력](../../core-rules/hit-points.md)을 회복합니다.

- **[다중 공격](multiattack-cave-bear-wild-shape.md) (행동)**: 한 대상에게 여러 번 공격합니다. (재충전: 전투마다.)

## 습득 방법

사용하는 크리처: [할신](../../creatures/halsin.md)

## 비고

- 할신만 쓸 수 있다. 기술적으로 할신은 이 능력을 클래스 행동으로 항상 알고 있지만, [야생 변신](wild-shape.md) 충전이 없으면 쓸 수 없다.
  - 보통은 [드루이드](../../classes/druid.md) 레벨이 2+ 필요하지만, [변신술사의 모자](../../equipment/headwear/shapeshifter-hat.md)가 부여하는 [야생 변신 충전](../other/wild-shape-charge.md)으로도 조건이 충족되므로 어떤 빌드로든 발동할 수 있다.
  - 발동에 *항상* 추가 행동이 들기 때문에, [땅의 회합](../../classes/subclasses/circle-of-the-land.md)이나 [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) 할신은 [행동](../../core-rules/resources.md)(동굴곰을 *제외한* 일반 목록)이나 [추가 행동](../../core-rules/resources.md)(동굴곰*만*)으로 야생 변신을 할 수 있다.

## 버그

- 할신을 2레벨 이상의 주문 슬롯이 없는 저레벨 주문시전자로 두면(예: 드루이드 2 / 바바리안 10 분배), 주문 슬롯을 쓰지 않고 [달빛 치유](lunar-mend.md)를 사용해 1d8 [생명력](../../core-rules/hit-points.md)을 회복할 수 있다.
- 다른 야생 변신 형태와 달리 동굴곰에는 `BlockSpellCast()` 제한이 없지만, 침묵 상태로 간주되기 때문에 보통은 여전히 두루마리를 시전할 수 없다. 예외는 [음성 구성요소](../../spells/technical/hasverbalcomponent-spell-flag.md)가 없으면서 캐릭터의 주문책에 없거나 아이템에 의존하는 주문이다:
  - 일부 부여된 주문: [마녀의 화살 발동](../../spells/level-0/activate-witch-bolt.md), [금속 가열: 피해 재적용](../../spells/level-2/heat-metal-reapply-damage.md), [달빛 광선 이동](../../spells/level-2/move-moonbeam.md), [불꽃 생성: 투척](../../spells/level-0/produce-flame-hurl.md), [활력 회복](../../spells/level-3/restore-vitality.md)
  - 일부 두루마리: [최면 문양 두루마리](../../items/consumables/scroll-of-hypnotic-pattern.md), [얼음 칼 두루마리](../../items/consumables/scroll-of-ice-knife.md)
  - [변형 마법: 은밀한 주문](../passive/metamagic-subtle-spell.md)을 쓰면 모든 두루마리와 나머지 부여된 주문을 쓸 수 있다: [번개 소환 발동](../../spells/level-3/activate-call-lightning.md), [주술 재적용](reapply-hex.md), [사냥꾼의 표식 재적용](../../spells/level-1/reapply-hunters-mark.md), [태양 광선 재시전](../../spells/level-6/recast-sunbeam.md), 그리고 [죽음의 구름](../../spells/level-5/cloudkill.md), [눈길 물기](../../spells/level-6/eyebite.md), [염동력](../../spells/level-5/telekinesis.md), [흡혈의 손길](../../spells/level-3/vampiric-touch.md)의 재시전 버전
