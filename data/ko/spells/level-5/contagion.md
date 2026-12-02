---
id: contagion
title_en: Contagion
title_ko: 전염
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Contagion
source_revision: 442467
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Necromancy spells
- Melee spell attacks
- Actions
uids:
- Target_Contagion
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# 전염 (Contagion)

**전염**은 [5레벨 사령술 주문](../spells.md)이다. 주문시전자가 자신이 고른 병으로 대상을 감염시킬 수 있게 해 주며, 그 결과 대상이 질병에 걸릴 수 있다.

## 설명

대상을 중독시키고, 자신이 고른 질병에 걸리게 할 수 있습니다.

감염되면 대상은 매 턴 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)을 합니다. 성공이 3회 쌓이면 회복합니다. 실패가 3회 쌓이면 주문시전자가 고른 질병에 걸립니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접 주문 [명중 굴림](../../core-rules/attacks.md)
  - 근접: 1.5 m (5 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_Contagion`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [전염: 오물열](https://bg3.wiki/wiki/Contagion:_Filth_Fever)
- [전염: 살점 부패](https://bg3.wiki/wiki/Contagion:_Flesh_Rot)
- [전염: 끈적이는 파멸](https://bg3.wiki/wiki/Contagion:_Slimy_Doom)
- [전염: 발작](https://bg3.wiki/wiki/Contagion:_Seizure)
- [전염: 정신 발화](https://bg3.wiki/wiki/Contagion:_Mindfire)
- [전염: 실명병](https://bg3.wiki/wiki/Contagion:_Blinding_Sickness)

## 습득 방법

클래스:

- 클래스 레벨 9: [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [포자의 회합](../../classes/subclasses/circle-of-the-spores.md) (회합 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (극지/숲/언더다크), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

## 비고

- 이 주문이 명중한 뒤, 대상은 내성 굴림에 3회 실패하기 전까지는 효과가 약한 전염 중독 상태에만 걸린다. 그 뒤에는 선택한 변형의 질병이 발병하며, 긴 휴식 후에도 유지되어 사실상 영구적으로 지속된다. 이를 제거하려면 [하급 회복](../level-2/lesser-restoration.md)이나 [비슷한 효과](../../conditions/technical/diseased-status-group.md)로 대상을 치유해야 한다.
- 전투 밖에서 NPC에게 전염을 시전하는 것은 공격적인 행동으로 간주되지 않는다.
  - 다만 주문을 시전할 때 명중 굴림이 빗나가면 공격적인 행동으로 *간주되며* NPC가 적대적으로 변할 수 있다.
  - [전염: 정신 발화](https://bg3.wiki/wiki/Contagion:_Mindfire)에 걸린 NPC는 모두에게 영구적으로 [적대적](https://bg3.wiki/wiki/Hostile)이 되므로, 퀘스트의 핵심 NPC에게는 바람직하지 않을 수 있다.
- 주문의 각 변형이 거는 상태들은 [중첩 ID](../../core-rules/conditions.md)를 공유하지 않는다. 즉 대상 하나가 서로 다른 여러 전염에 동시에 걸릴 수 있다.
