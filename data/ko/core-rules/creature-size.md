---
id: creature-size
title_en: Creature size
title_ko: 크리처 크기
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Creature_size
source_revision: 445160
source_lastmod: '2026-11-26T21:42:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 크리처 크기 (Creature size)

**[크리처](creatures.md)의 크기**는 그 크리처가 얼마나 큰지를 나타낸다.

## 개요

크리처 크기는 모델의 치수, 물리적으로 차지하는 공간, 무게, 그리고 [바위 틈](https://bg3.wiki/wiki/Rocky_Crevice)이나 [굴 구멍](https://bg3.wiki/wiki/Burrow_Hole) 등을 통해 환경과 상호작용할 수 있는지와 같은 다른 매개변수를 대략적으로 알려 준다.

크리처의 크기와 무게는 크리처를 선택한 뒤 *살펴보기*를 고르거나, 커서로 대상을 지정하고 해당 단축키를 눌러 확인할 수 있다.

크리처의 무게는 누가 또는 무엇이 그 크리처를 [던지기](../features/actions/throw.md)나 [밀치기](../features/actions/shove.md)할 수 있는지에 영향을 준다.

- 크리처는 무게가 0.2×근력2kg 또는 0.4×근력2lbs 이하인 아이템과 다른 크리처를 던질 수 있다.
  - 예를 들어 근력이 18이면 무게 0.2×182kg=64.8kg(또는 130 lbs) 이하의 물체를 던질 수 있다.
- 크리처의 크기가 바뀌면 무게도 아래 분류에 맞도록 필요한 만큼 조정된다.
- 크리처가 [사망](../conditions/dead.md) 상태이면 소지품에 든 모든 아이템의 무게가 크리처 시체의 무게에 더해지며([보관함](../items/other/containers.md)처럼 취급된다), 살아 있을 때보다 던지거나 다른 방법으로 옮기는 데 더 높은 근력이 필요하다.

## 크기 분류

| 크기 | kg | lbs | kg | lbs | 크리처 예시 |
|---|---|---|---|---|---|
| 초소형 | 0 | 0 | 6 | 12 | [고양이](https://bg3.wiki/wiki/Cat), [바위 거미](https://bg3.wiki/wiki/Crag_Spider), [개구리](https://bg3.wiki/wiki/Frog), [공기 정령](https://bg3.wiki/wiki/Air_Elemental) |
| 소형 | 11 | 22 | 40 | 80 | [하플링](../races/halfling.md), [노움](../races/gnome.md), [고블린](../races/goblin.md), [다이어 레이븐](https://bg3.wiki/wiki/Dire_Raven) |
| 중형 | 45 | 90 | 200 | 400 | [인간](../races/human.md), [드워프](../races/dwarf.md)[1], 그리고 그 외 대부분의 [플레이 가능 종족](https://bg3.wiki/wiki/Race) |
| 대형 | 205 | 410 | 5,000 | 10,000 | [오우거](https://bg3.wiki/wiki/Ogre_(creature)), [아울베어](https://bg3.wiki/wiki/Owlbear), [안수르](https://bg3.wiki/wiki/Ansur)[2] |
| 거대형 | 5,005 | 10,010 | 50,000 | 100,000 | [레드 드래곤](https://bg3.wiki/wiki/Red_Dragon) |
| 초대형 | 50,005 | 100,010 | 500,000 | 1,000,000 | [노틸로이드](https://bg3.wiki/wiki/Nautiloid_(Creature)) |

## 크기 변경

### 형태 변화

크리처의 형태가 바뀌면(아래 표의 예시 참고), 물려받는 매개변수에는 위 표에 따른 해당 형태의 크기와 무게가 포함된다.

| 상태 | 크기 | 출처 | 지속 시간 |
|---|---|---|---|
| [변장](https://bg3.wiki/wiki/Disguise_Self_(condition)) | 해당 [종족의](https://bg3.wiki/wiki/Race) 크기 (노움과 하플링은 소형, 그 외는 중형) | [변신자의 가면](https://bg3.wiki/wiki/Mask_of_the_Shapeshifter) ([변신](https://bg3.wiki/wiki/Shapeshift)) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [변장](https://bg3.wiki/wiki/Disguise_Self_(condition)) | 해당 [종족의](https://bg3.wiki/wiki/Race) 크기 (노움과 하플링은 소형, 그 외는 중형) | [변장](../spells/level-1/disguise-self.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [변장](https://bg3.wiki/wiki/Disguise_Self_(condition)) | 해당 [종족의](https://bg3.wiki/wiki/Race) 크기 (노움과 하플링은 소형, 그 외는 중형) | [여러 얼굴의 가면](https://bg3.wiki/wiki/Mask_of_Many_Faces) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [변장](https://bg3.wiki/wiki/Disguise_Self_(condition)) | 해당 [종족의](https://bg3.wiki/wiki/Race) 크기 (노움과 하플링은 소형, 그 외는 중형) | [외견 변화](https://bg3.wiki/wiki/Seeming) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 오소리](https://bg3.wiki/wiki/Wild_Shape:_Badger_(condition)) | 중형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 북극곰](https://bg3.wiki/wiki/Wild_Shape:_Polar_Bear_(condition)) | 대형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 고양이](https://bg3.wiki/wiki/Wild_Shape:_Cat_(condition)) | 초소형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 거대 거미](https://bg3.wiki/wiki/Wild_Shape:_Giant_Spider_(condition)) | 중형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 다이어 울프](https://bg3.wiki/wiki/Wild_Shape:_Dire_Wolf_(condition)) | 중형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 다이어 레이븐](https://bg3.wiki/wiki/Wild_Shape:_Dire_Raven_(condition)) | 소형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 딥 로데](https://bg3.wiki/wiki/Wild_Shape:_Deep_Roth%C3%A9_(condition)) | 대형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 표범](https://bg3.wiki/wiki/Wild_Shape:_Panther_(condition)) | 중형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 아울베어](https://bg3.wiki/wiki/Wild_Shape:_Owlbear_(condition)) | 대형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 검치호](https://bg3.wiki/wiki/Wild_Shape:_Sabre-Toothed_Tiger_(condition)) | 중형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 딜로포사우루스](https://bg3.wiki/wiki/Wild_Shape:_Dilophosaurus_(condition)) | 대형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 공기 미르미돈](https://bg3.wiki/wiki/Wild_Shape:_Air_Myrmidon_(condition)) | 소형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 대지 미르미돈](https://bg3.wiki/wiki/Wild_Shape:_Earth_Myrmidon_(condition)) | 중형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 화염 미르미돈](https://bg3.wiki/wiki/Wild_Shape:_Fire_Myrmidon_(condition)) | 소형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 변신: 물의 미르미돈](https://bg3.wiki/wiki/Wild_Shape:_Water_Myrmidon_(condition)) | 중형 | [야생 변신](../features/actions/wild-shape.md) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [기체 형상](https://bg3.wiki/wiki/Gaseous_Form_(condition)) | 초소형 | [기체 형상](https://bg3.wiki/wiki/Gaseous_Form) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [기체 형상](https://bg3.wiki/wiki/Gaseous_Form_(condition)) | 초소형 | [안개 자세](https://bg3.wiki/wiki/Mist_Stance) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [기체 형상](https://bg3.wiki/wiki/Gaseous_Form_(condition)) | 초소형 | [바람 걸음](https://bg3.wiki/wiki/Wind_Walk) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [야생 마법: 고양이 형상](https://bg3.wiki/wiki/Wild_Magic:_Cat_Form) | 초소형 | [야생 마법: 고양이와 개](https://bg3.wiki/wiki/Wild_Magic:_Cats_and_Dogs) | 지속 시간: 2 턴 |
| [야생 마법: 개 형상](https://bg3.wiki/wiki/Wild_Magic:_Dog_Form) | 소형 | [야생 마법: 고양이와 개](https://bg3.wiki/wiki/Wild_Magic:_Cats_and_Dogs) | 지속 시간: 2 턴 |
| [변이](https://bg3.wiki/wiki/Polymorphed) | 중형 | [야생 마법: 변이](https://bg3.wiki/wiki/Wild_Magic:_Polymorph) | 지속 시간: 2 턴 |
| [변이](https://bg3.wiki/wiki/Polymorphed) | 중형 | [변이](https://bg3.wiki/wiki/Polymorph) | 지속 시간: 5 턴 |
| [두꺼비 모드](https://bg3.wiki/wiki/Toad_Mode) | 초소형 | [돌리 돌리 돌리](https://bg3.wiki/wiki/Dolly_Dolly_Dolly) | 지속 시간: 1 턴 |
| [큰 돼지](https://bg3.wiki/wiki/Big_Pig) | 중형 | [돌리 돌리 돌리](https://bg3.wiki/wiki/Dolly_Dolly_Dolly) | 지속 시간: 1 턴 |
| [소 수다](https://bg3.wiki/wiki/Cattle_Prattle) | 대형 | [돌리 돌리 돌리](https://bg3.wiki/wiki/Dolly_Dolly_Dolly) | 지속 시간: 1 턴 |
| [디스플레이서 비스트 형상](https://bg3.wiki/wiki/Displacer_Beast_Form) | 중형 | [디스플레이서 비스트 형상](https://bg3.wiki/wiki/Displacer_Beast_Shape) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |
| [학살자 형상](https://bg3.wiki/wiki/Slayer_Form) | 대형 | [학살자 (클래스 행동)](https://bg3.wiki/wiki/Slayer_(Class_Action)) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |

### 확대와 축소

또한 아래 표와 같이 크리처의 크기를 추가로 변경해 인접한 분류로 옮길 수 있다.

- 크리처는 초대형보다 크거나 초소형보다 작은 분류로 바뀔 수 없다.
  - 물리적 모델 같은 다른 매개변수는 여전히 크기가 바뀔 수 있다.
- 확대된 무게=원래 무게×2.35 또는 새 크기의 최소 무게 중 더 큰 값.
- 축소된 무게=원래 무게2.35 또는 새 크기의 최대 무게 중 더 작은 값.
- [중첩 ID](https://bg3.wiki/wiki/Stack_ID)가 *같은* 상태(아래 표 참고)는 다른 것이 적용되면 교체되며, 중첩되지 않는다.
  - 예를 들어 [확대](https://bg3.wiki/wiki/Enlarged_(duergar))에 걸린 [두에르가](../races/dwarf.md)는 대형이며, [덩치 큰 친구가 누구야?](https://bg3.wiki/wiki/Whossa_Large_Fellow%3F)를 사용하면 먼저 확대가 해제된 뒤 새로 적용된다.
  - [축소](https://bg3.wiki/wiki/Reduced) 상태인 크리처에게 [확대](https://bg3.wiki/wiki/Enlarge)를 사용하면 (처음 출처와 관계없이) 먼저 축소가 해제된 뒤 확대가 적용되어, 전체 크기가 2단계 바뀐다. 확대 상태인 크리처에게 [축소](https://bg3.wiki/wiki/Reduce)를 사용하면 반대로 크리처의 크기가 2단계 줄어든다.
  - [거인 형상](https://bg3.wiki/wiki/Giant_Form_(condition))과 [거인의 격노](https://bg3.wiki/wiki/Giant's_Rage_(condition))는 추가 효과가 있는 별개의 상태이지만, 여전히 확대와 축소를 덮어쓴다.
- 중첩 ID가 *다른* 상태는 중첩될 *수 있으며*, 그에 맞게 크리처의 크기를 바꾼다.
  - 확대 상태인 크리처가 [거상의 영약](https://bg3.wiki/wiki/Elixir_of_the_Colossus)을 사용하면 크기 분류가 한 단계 더 커진다. 이 증가는 일반적인 한 단계 크기 증가보다 불안정한 것으로 보인다.*[참고: 버그]*
  - [거상의 영약](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition)) 상태인 크리처가 이후 축소되면 원래 크기로 돌아간다. 그 뒤 어느 한 효과가 끝나거나 교체되면 그에 맞게 다시 바뀐다.
- 이러한 변화는 [야생 변신](../features/actions/wild-shape.md) 같은 형태 변화를 반영한 *뒤에* 적용된다.
  - 따라서 중형 [고양이](https://bg3.wiki/wiki/Cat_(wild_shape)), 초대형 [아울베어](https://bg3.wiki/wiki/Owlbear), 초소형 [양](https://bg3.wiki/wiki/Sheep) 등 여러 조합이 가능하다.
- 명예 모드에서 [거상의 영약](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition))은 [축소](https://bg3.wiki/wiki/Reduced), [확대](https://bg3.wiki/wiki/Enlarged), [거인 형상](https://bg3.wiki/wiki/Giant_Form_(condition))과 함께 적용될 수 없지만, [거인의 격노](https://bg3.wiki/wiki/Giant's_Rage_(condition))와는 여전히 중첩될 수 있다.

| [중첩 ID](conditions.md) | 상태 | 크기 변화 | 출처 | 지속 시간 |
|---|---|---|---|---|
| `SIZE` | [축소](https://bg3.wiki/wiki/Reduced) | -1 | [축소의 기름](https://bg3.wiki/wiki/Oil_of_Diminution) | 지속 시간: 2 턴 |
| `SIZE` | [축소](https://bg3.wiki/wiki/Reduced) | -1 | [세탄](https://bg3.wiki/wiki/Sethan) ([세탄: 축소](https://bg3.wiki/wiki/Sethan:_Reduce)) | 지속 시간: 5 턴 |
| `SIZE` | [축소](https://bg3.wiki/wiki/Reduced) | -1 | [축소](https://bg3.wiki/wiki/Reduce) | 지속 시간: 10 턴 |
| `SIZE` | [확대](https://bg3.wiki/wiki/Enlarged) | +1 | [확대](https://bg3.wiki/wiki/Enlarge) | 지속 시간: 10 턴 |
| `SIZE` | [확대](https://bg3.wiki/wiki/Enlarged) | +1 | [확대 (두에르가)](https://bg3.wiki/wiki/Enlarge_(duergar)) | 지속 시간: 10 턴 |
| `SIZE` | [확대](https://bg3.wiki/wiki/Enlarged) | +1 | [빅보이의 장난감](https://bg3.wiki/wiki/Bigboy's_Chew_Toy) ([덩치 큰 친구가 누구야?](https://bg3.wiki/wiki/Whossa_Large_Fellow%3F)) | 지속 시간: 10 턴 |
| `SIZE` | [거인의 격노](https://bg3.wiki/wiki/Giant's_Rage_(condition)) | +1 | [거인 바바리안](../classes/subclasses/giant-barbarian-subclass.md)의 [거인의 격노](https://bg3.wiki/wiki/Giant's_Rage) | 지속 시간: 10 턴 |
| `SIZE` | [거인 형상](https://bg3.wiki/wiki/Giant_Form_(condition)) | +1 | [발두란의 거인 학살자](https://bg3.wiki/wiki/Balduran's_Giantslayer) ([거인 형상](https://bg3.wiki/wiki/Giant_Form)) | 지속 시간: 10 턴 |
| `ALCH_ELIXIR` | [거상의 영약](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition)) | +1 | [거상의 영약](https://bg3.wiki/wiki/Elixir_of_the_Colossus) | 지속 시간: [긴 휴식](https://bg3.wiki/wiki/Long_rest)까지 |

## 버그

- 4가지 확대 상태([확대](https://bg3.wiki/wiki/Enlarged) 등) 중 하나로 크리처가 거대형이나 초대형이 되었을 때, 그로 인한 무게 증가(크기 증가는 아님)는 불안정하다. 행동을 수행하거나 상태를 얻거나 잃을 때 무게 증가가 사라지거나 다시 생길 수 있다.
- 별 형상을 제외한 [변이](https://bg3.wiki/wiki/Polymorphed_(status_group))는 [축소](https://bg3.wiki/wiki/Reduced)와 이미 걸려 있던 확대 상태로 인한 크기 분류 조정을 모두 두 배로 만든다(무게나 겉보기 크기는 해당하지 않는다). 예를 들어 엘프로 [변장](https://bg3.wiki/wiki/Disguise_Self_(condition))한 축소 상태의 캐릭터는 소형이 아니라 초소형이지만, 무게는 여전히 32 kg(64 lb)이다.

## 비고 및 참고 자료

1. ↑ 드워프는 키가 작고 [이동 속도](resources.md)가 낮지만 실제로 중형 크리처이며, 다른 게임 메커니즘과도 그에 맞게 상호작용한다.
2. ↑ 안수르의 크기는 죽었을 때는 거대형, 살아 있을 때는 대형으로 표시된다. 이는 캐릭터 능력치 항목 두 개, 즉 거대형인 GameSize와 4000kg인 Weight 때문이다. 죽은 안수르의 시체는 (전리품을 얻을 수 있는 시체처럼) 게임 오브젝트로 취급되며, 게임은 GameSize 항목을 참조해 안수르를 거대형으로 분류한다. 살아 있는 안수르는 변신한 캐릭터로 취급되며, 게임은 Weight 항목을 참조하고 그 값에 따라 안수르를 대형으로 분류한다. 그 결과 살아 있는 안수르는 보통 거대형 캐릭터에게 통하지 않는 주문과 공격의 영향을 받을 수 있다.
