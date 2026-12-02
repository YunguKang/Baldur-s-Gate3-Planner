---
id: mage-hand
title_en: Mage Hand
title_ko: 마법사의 손
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Mage_Hand
source_revision: 414581
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Conjuration spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_MageHand
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
---

# 마법사의 손 (Mage Hand)

**마법사의 손**은 [소마법 (소환술)](../spells.md)이다. 물체와 상호작용할 수 있는 유령 같은 손을 불러낸다.

## 설명

물체를 조작하고 상호작용할 수 있는 유령 같은 손을 만든다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 재충전: [짧은 휴식](../../core-rules/resting.md)

## 기술 정보

UID

`Target_MageHand`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 마법사의 손 (크리처)

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **3** (-4) | [지능](../../core-rules/abilities/intelligence.md) **2** (-4) | [지혜](../../core-rules/abilities/wisdom.md) **1** (-5) | [매력](../../core-rules/abilities/charisma.md) **1** (-5) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 10턴 | 10턴 | 10턴 |
| 생명력 | 생명력 | 생명력 | 3 | 3 | 3 |
| 방어력 | 방어력 | 방어력 | 5 | 5 | 5 |
| 크기 | 크기 | 크기 | 초소형 | 초소형 | 초소형 |

- **[밀치기](../../features/actions/shove.md) (추가 행동)**: 대상을 밀어내려 시도한다. 성공 확률은 [운동](../../core-rules/skills/athletics.md)에 따라 달라지며, 숨음 또는 투명 상태이면 더 높아진다.

- **[던지기](../../features/actions/throw.md) (행동)**: 주변이나 소지품에 있는 캐릭터 또는 아이템을 던진다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md), [무리지기](../../classes/subclasses/swarmkeeper.md)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md), [메피스토펠레스 티플링](../../races/tiefling.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md), [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md), [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md), [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [진니 반지](../../equipment/rings/djinni-ring.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 시전 횟수에 제한(짧은 휴식마다 한 번)이 있는 유일한 *소마법*이다. 이는 소마법의 기본 개념과 다소 어긋난다. [패밀리어 찾기](../level-1/find-familiar.md)도 짧은 휴식마다 한 번만 시전할 수 있지만, 그것은 소마법이 아니라 주문이다.
- [기스양키](../../races/githyanki.md)와 [비전 괴도](../../classes/subclasses/arcane-trickster.md)는 투명한 특수 버전의 마법사의 손을 시전할 수 있다.
  - 기스양키 버전은 [기스양키 초능력: 마법사의 손](githyanki-psionics-mage-hand.md)이라는 종족 능력으로 얻지만 [긴 휴식](../../core-rules/resting.md)마다 한 번만 시전할 수 있다.
  - 비전 괴도의 [마법사의 손 요술](../../features/passive/mage-hand-legerdemain.md) 특성이 있으면 손이 투명해지고 소환 지속 시간이 영구로 늘어난다(위에 나온 대로 보통은 10턴이다).
  - 이 능력은 대체로 짧은 휴식마다 한 번만 쓸 수 있지만, [비전 괴도](../../classes/subclasses/arcane-trickster.md)는 [마법 입문자](../../feats/feats.md) 재주나 다른 주문 시전 클래스로의 멀티클래스 같은 외부 경로로 마법사의 손 소마법을 얻어 두 번째 시전 기회를 얻을 수 있다. 비전 괴도가 시전하는 소마법은 어느 버전이든 영구 지속과 투명을 포함한 요술의 강화 효과를 받는다. 다만 이런 중복 습득은 한 번만 가능하다. 게임 인터페이스가 이후의 재주나 클래스로 같은 소마법을 세 번째로 선택하지 못하게 막기 때문이다. 이 버전들을 익히는 순서(하위 클래스에서 먼저든 외부 경로에서 먼저든)는 결과에 영향을 주지 않는다.
- [흐라크니르 팔보호대](https://bg3.wiki/wiki/Hr'a'cknir_Bracers)를 착용하면 마법사의 손을 [추가 행동](../../core-rules/resources.md)으로 시전할 수 있다.
- 손이 [유도 무기](../../features/passive/homing-weapon.md)로 표시된 무기를 바닥에서 집어 던지면, 무기가 돌아올 때 손의 시전자에게 즉시 장착되고 기존 장비는 해제된다. 손이 자기 소지품에 있는 귀환 무기를 던지면 무기는 손에 장착된다(돌아오는 손도끼는 예외로, 소지품으로 돌아간다).
- 마법사의 손은 [가시 구근](https://bg3.wiki/wiki/Spiked_Bulb) 및 [부우알의 은총](../../conditions/boooals-benediction.md)과 함께 쓰면, 파티원의 귀중한 행동 자원을 쓰지 않고도 전투에서 [이점](../../core-rules/advantage.md)을 주는 데 효과적이다.
- 마법사의 손에는 두 가지 영창이 있다. **Veni Et Iuva Me**는 라틴어로 *"와서 나를 도우라"*, **Voco**는 라틴어로 *"내가 부른다/소환한다"*라는 뜻이다.

## 버그

- 마법사의 손은 [기회 공격](../../features/passive/opportunity-attack.md)을 가지고 있지만 [반응](../../core-rules/resources.md)이 없어 사용할 수 없다.
