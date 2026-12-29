<div align="center">

# XXD Panel All｜스타일 총목록

**514가지 사진 스타일의 입구. 사진과 용도를 알려 주면 스타일을 고르고, 비교하고, 한꺼번에 만들어 줍니다.**

<a href="README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <strong>한국어</strong> · <a href="README.ar.md">العربية</a>

</div>

<table>
  <tr>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-001"><img src="./assets/roster/001.jpg" alt="XXD Panel 001 · 떨리는 검은 선 · 드라이 브러시 · 옛 잡지 삽화"></a></td>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-062"><img src="./assets/roster/062.jpg" alt="XXD Panel 062 · 삐뚤빼뚤 검은 선 · 단색 포인트 채색 · 흰 메모장"></a></td>
    <td width="33%"><a href="https://github.com/nevertoday/xxd-panel-350"><img src="./assets/roster/350.jpg" alt="XXD Panel 350 · 네온 정령"></a></td>
  </tr>
</table>

## 무엇인가요

XXD Panel은 사진을 포스터, 일러스트, 배경화면으로 다시 그리는 AI Skill 모음으로, 번호마다 스타일이 하나씩 있고 지금 514개가 서로 독립돼 있습니다. `xxd-panel-all`은 그 입구이며 Claude Code, Codex 등 Skills를 지원하는 에이전트에서 씁니다:

- **골라 줍니다:** 사진이나 주제를 주면 설치된 스타일 가운데 하나 또는 세 개를 추천하고, 왜 이 사진에 맞는지 알려 줍니다.
- **비교해 줍니다:** 같은 사진을 여러 스타일로 한 장씩 만들어 나란히 볼 수 있습니다.
- **한꺼번에 만듭니다:** 폴더를 주면 전부 같은 스타일로, 또는 사진마다 가장 맞는 스타일로 만듭니다.
- **직접 그리지는 않습니다:** 실제로 그리는 것은 번호가 붙은 스타일 Skill입니다. 총목록은 고르고 넘겨줄 뿐, 스타일을 섞지 않습니다.

## 세 단계로 시작하기

**1. 총목록과 마음에 드는 스타일 몇 개를 설치.** 설치하지 않은 스타일도 소개하고 추천할 수 있지만, 이미지는 설치한 스타일로만 만듭니다:

```bash
npx skills add https://github.com/nevertoday/xxd-panel-all --skill xxd-panel-all
npx skills add https://github.com/nevertoday/xxd-panel-001 --skill xxd-panel-001
```

여러 개를 한 번에:

```bash
for n in 001 062 350; do npx skills add https://github.com/nevertoday/xxd-panel-$n --skill xxd-panel-$n; done
```

설치 후 에이전트 세션을 다시 시작하세요.

**2. 에이전트가 이미지를 생성할 수 있는지 확인.** 이 Skill에는 자체 이미지 모델이 없고, 에이전트의 이미지 생성(GPT Image 2 권장)을 사용합니다.

- Codex는 내장 이미지 생성이 켜져 있으면 바로 쓸 수 있습니다.
- Claude Code처럼 내장 이미지 생성이 없는 에이전트는 OpenAI 호환 이미지 API가 필요합니다. 5분 정도면 됩니다: [이미지 생성 설정](#이미지-생성-설정).

잘 모르겠다면 그냥 써 보세요. 생성할 수 없으면 작업을 시작하기 전에 Skill이 멈추고 알려 줍니다.

**3. 사진을 보내고 한 문장으로 말하기:**

> xxd-panel-all로 이 사진에 맞는 스타일 세 개를 이유와 함께 추천해 줘.

고르고 나면 사진은 그 스타일의 Skill로 넘어가고, 레이아웃·비율·글자는 그쪽에서 묻습니다. 결과물은 `~/Desktop/xxd/xxd-panel-NNN/`에 저장됩니다.

## 이렇게 말하면 됩니다

파라미터를 외울 필요 없이 그대로 말하세요:

| 원하는 것 | 이렇게 말하기 |
|---|---|
| 추천받기 | 이 사진에 맞는 스타일은? 세 개 추천하고 이유도 |
| 느낌으로 찾기 | 검은 선에 여백이 많은 스타일 있어? |
| 용도로 찾기 | 휴대폰 배경화면에 어울리는 스타일은? |
| 번호 지정 | 062로 이 사진을 만들어 줘 |
| 비교 | 001, 062, 350으로 한 장씩 만들어 비교하게 해 줘 |
| 폴더, 같은 스타일 | 이 폴더 전부 014로 위아래 비교로 만들어 줘 |
| 폴더, 자동 배정 | 이 폴더의 사진마다 가장 맞는 스타일을 골라 줘 |
| 지난번과 같이 | 지난번 설정 그대로 |

## 전체 스타일

모두 514개. 각 이미지는 그 스타일의 좌우 비교 샘플 한 장입니다(왼쪽 사진, 오른쪽 디자인). 누르면 저장소가 열려 더 많은 샘플과 사용법을 볼 수 있습니다.

<!-- xxd-soldier-roster:start -->

<details open>
<summary><strong>001–050</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-001"><img src="./assets/roster/001.jpg" alt="XXD Panel 001 · 떨리는 검은 선 · 드라이 브러시 · 옛 잡지 삽화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-001"><strong>001</strong> · 떨리는 검은 선 · 드라이 브러시 · 옛 잡지 삽화</a><br><sub>사진 한 장을 종이 결이 살아 있는, 가볍고 조금 서툴고 유머러스한 레트로 손그림 일러스트로 그려 냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-002"><img src="./assets/roster/002.jpg" alt="XXD Panel 002 · 삐뚤한 색글씨 · 파스텔 드라이 브러시 · 그림책 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-002"><strong>002</strong> · 삐뚤한 색글씨 · 파스텔 드라이 브러시 · 그림책 카드</a><br><sub>사진을 바우하우스풍 기하 도형과 손이 떨린 듯한 윤곽선, 옛 인쇄물처럼 판이 어긋난 느낌이 살짝 담긴 레트로 에디토리얼 일러스트로 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-003"><img src="./assets/roster/003.jpg" alt="XXD Panel 003 · 가시 돋친 검은 철사 · 연속 선화 · 극장 프로그램" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-003"><strong>003</strong> · 가시 돋친 검은 철사 · 연속 선화 · 극장 프로그램</a><br><sub>사진 속 방향, 연결, 압박, 돌파구를 고요하지만 팽팽한 검은 연속 선 몇 줄에 담아냅니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-004"><img src="./assets/roster/004.jpg" alt="XXD Panel 004 · 반쪽 컬러 사진 · 가는 단색 선화 · 전시 안내지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-004"><strong>004</strong> · 반쪽 컬러 사진 · 가는 단색 선화 · 전시 안내지</a><br><sub>실제 도시나 장소의 한 장면을 정밀하고 가는 단색 선화와 기하학적 투시로 다듬어, 소장용 포스터에 담아냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-005"><img src="./assets/roster/005.jpg" alt="XXD Panel 005 · 짙은 바탕 밝은 창 · 실크스크린 오버프린트 · 동화 구멍책" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-005"><strong>005</strong> · 짙은 바탕 밝은 창 · 실크스크린 오버프린트 · 동화 구멍책</a><br><sub>사진을 커다란 어두운 색 덩어리로 감싸고, 중요한 곳에만 밝은 색이 반짝이는 동화 판화로 압축합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-006"><img src="./assets/roster/006.jpg" alt="XXD Panel 006 · 거친 종이 선화 · 아크릴 평면 채색 · 아트북 케이스" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-006"><strong>006</strong> · 거친 종이 선화 · 아크릴 평면 채색 · 아트북 케이스</a><br><sub>사진을 작은 피사체 하나로 단순화해 넓은 종이 여백에 놓으니 아트북 표지 같습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-007"><img src="./assets/roster/007.jpg" alt="XXD Panel 007 · 흰 종이 가는 검은 글씨 · 부분 해체 · 관찰 수첩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-007"><strong>007</strong> · 흰 종이 가는 검은 글씨 · 부분 해체 · 관찰 수첩</a><br><sub>사진을 해체해 작은 그림과 단면, 짧은 손글씨 문장으로 엮은 일상 관찰 수첩 한 페이지로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-008"><img src="./assets/roster/008.jpg" alt="XXD Panel 008 · 파스텔 아치교 · 아이소메트릭 시점 · 퍼즐 스테이지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-008"><strong>008</strong> · 파스텔 아치교 · 아이소메트릭 시점 · 퍼즐 스테이지</a><br><sub>사진 속 사람과 이야기를 모뉴먼트 밸리처럼 밝고 고요한 파스텔 톤의 불가능한 공간으로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-009"><img src="./assets/roster/009.jpg" alt="XXD Panel 009 · 미색지 위 외딴 실루엣 · 하프톤 망점 · 넘버링 판화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-009"><strong>009</strong> · 미색지 위 외딴 실루엣 · 하프톤 망점 · 넘버링 판화</a><br><sub>사진을 아주 작은 중심점으로 압축해 넓은 종이 위에 두고, 조밀한 상태에서 점점 성겨지는 하프톤 망점으로 거리감과 공기감을 찍어 냅니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-010"><img src="./assets/roster/010.jpg" alt="XXD Panel 010 · 하얗게 파낸 실루엣 · 크레용 드라이 터치 · 동화책 챕터 컷" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-010"><strong>010</strong> · 하얗게 파낸 실루엣 · 크레용 드라이 터치 · 동화책 챕터 컷</a><br><sub>사진을 흰색에 가까운 종이 위에 굵은 검은 크레용으로 칠한, 검정과 흰색뿐인 동화책 실루엣으로 간결하게 옮깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-011"><img src="./assets/roster/011.jpg" alt="XXD Panel 011 · 흐르는 검은 선 · 포인트 채색 · 예술영화 오프닝" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-011"><strong>011</strong> · 흐르는 검은 선 · 포인트 채색 · 예술영화 오프닝</a><br><sub>사진을 천천히 바라볼 수 있는 가느다란 검은 연속선 한 줄로 압축하고, 의미 있는 색 한 점만 남깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-012"><img src="./assets/roster/012.jpg" alt="XXD Panel 012 · 단색 밀집 선화 · 기하학적 그리드 구도 · 측량 도면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-012"><strong>012</strong> · 단색 밀집 선화 · 기하학적 그리드 구도 · 측량 도면</a><br><sub>밀집된 단색 선이 모여 사진 속 주 피사체가 드러나고, 외곽에서는 기하학적 그리드 질서를 이루는 가는 선이 바깥으로 퍼져 나갑니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-013"><img src="./assets/roster/013.jpg" alt="XXD Panel 013 · 톱니 테두리 담채 · 보이지 않는 그리드 · 여행 티켓" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-013"><strong>013</strong> · 톱니 테두리 담채 · 보이지 않는 그리드 · 여행 티켓</a><br><sub>왼쪽은 수채화이고 오른쪽은 반권인, 잘 간직해 둔 듯한 여행 티켓 한 장에 사진을 담습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-014"><img src="./assets/roster/014.jpg" alt="XXD Panel 014 · 접힌 큰 글자 · 입체 종이접기 · 전시관 미니어처" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-014"><strong>014</strong> · 접힌 큰 글자 · 입체 종이접기 · 전시관 미니어처</a><br><sub>접힌 자국과 절단면, 종이 섬유가 보이는 현대 종이접기 조각품으로 사진을 재구성합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-015"><img src="./assets/roster/015.jpg" alt="XXD Panel 015 · 단색 기하 색면 · 편집 타이포그래피 · 전시 도록" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-015"><strong>015</strong> · 단색 기하 색면 · 편집 타이포그래피 · 전시 도록</a><br><sub>사진을 해체해 필요한 것만 추린 뒤, 몇 개의 기하 색면으로 재구성하고 작고 정교한 글자로 짠 편집 타이포그래피를 더해 아트북 한 페이지처럼 만듭니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-016"><img src="./assets/roster/016.jpg" alt="XXD Panel 016 · 파도치는 잉크 점 · 단색 실크스크린 · 기상 관측도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-016"><strong>016</strong> · 파도치는 잉크 점 · 단색 실크스크린 · 기상 관측도</a><br><sub>사진 속에서 실제로 벌어지는 일을 아주 작은 주인공 하나와 주변을 감싸는 움직임 하나로 압축합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-017"><img src="./assets/roster/017.jpg" alt="XXD Panel 017 · 굵은 검은 손그림 선 · 평면 채색 · 여행 책자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-017"><strong>017</strong> · 굵은 검은 손그림 선 · 평면 채색 · 여행 책자</a><br><sub>사진을 거친 검은 손그림 선으로 윤곽을 잡고 밝은 평면 채색을 더한 서툴고 천진한 한국식 편집 일러스트로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-018"><img src="./assets/roster/018.jpg" alt="XXD Panel 018 · 무광 색면 · 여러 겹 종이 오리기 · 쇼윈도 무대" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-018"><strong>018</strong> · 무광 색면 · 여러 겹 종이 오리기 · 쇼윈도 무대</a><br><sub>오려 낸 중심 피사체 하나, 전경·중경·배경 종이 몇 겹, 정교한 작은 글자로 사진을 수공예 여러 겹 종이 오리기 작품으로 다시 만듭니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-019"><img src="./assets/roster/019.jpg" alt="XXD Panel 019 · 굵은 큰 제목 · 제한 별색 평면 채색 · 옛 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-019"><strong>019</strong> · 굵은 큰 제목 · 제한 별색 평면 채색 · 옛 포스터</a><br><sub>사진 속 피사체와 그 사이의 관계를 여전히 알아볼 수 있게 복고 모더니즘 그래픽 일러스트로 재구성합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-020"><img src="./assets/roster/020.jpg" alt="XXD Panel 020 · 사선 물감 섬 · 팔레트 나이프 임파스토 · 종이 부조" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-020"><strong>020</strong> · 사선 물감 섬 · 팔레트 나이프 임파스토 · 종이 부조</a><br><sub>사진 속 대상과 이야기를 두꺼운 임파스토 물감 덩어리 속에서 솟아난, 만져질 듯한 입체 미니어처 장면으로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-021"><img src="./assets/roster/021.jpg" alt="XXD Panel 021 · 검은 면 선화 · 프레임을 벗어나는 구도 · 콘티 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-021"><strong>021</strong> · 검은 면 선화 · 프레임을 벗어나는 구도 · 콘티 카드</a><br><sub>사진 속 피사체가 순수한 검은색 직사각형에서 몸을 내밀게 하고, 떨리는 검은 선과 흰색 네거티브 형태로 검은색, 흰색, 회색만 써서 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-022"><img src="./assets/roster/022.jpg" alt="XXD Panel 022 · 새까만 네모 · 프레임을 벗어나는 구도 · 칼럼 삽화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-022"><strong>022</strong> · 새까만 네모 · 프레임을 벗어나는 구도 · 칼럼 삽화</a><br><sub>사진 속 피사체를 유려한 선화로 그려 새까만 직사각형 밖으로 벗어나게 하고, 가장 중요한 한 곳에만 색을 입힙니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-023"><img src="./assets/roster/023.jpg" alt="XXD Panel 023 · 가지 그림자 장식창 · 소프트 포커스 · 정원 담장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-023"><strong>023</strong> · 가지 그림자 장식창 · 소프트 포커스 · 정원 담장</a><br><sub>피사체에 맞춰 고른 중국 전통 장식창 안에 사진을 담아, 창살 사이로 든 햇빛이 연한 색 벽에 내려앉은 듯 표현합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-024"><img src="./assets/roster/024.jpg" alt="XXD Panel 024 · 옅은 띠 · 프레임을 벗어나는 구도 · 브랜드 카탈로그" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-024"><strong>024</strong> · 옅은 띠 · 프레임을 벗어나는 구도 · 브랜드 카탈로그</a><br><sub>사진 속 실제 피사체가 옅은 색의 좁고 긴 기하학적 배경 창을 가로지르는 미니멀한 고급 상업 포스터를 만듭니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-025"><img src="./assets/roster/025.jpg" alt="XXD Panel 025 · 파스텔 큰 실루엣 · 여백 오려내기 · 전시회 티켓" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-025"><strong>025</strong> · 파스텔 큰 실루엣 · 여백 오려내기 · 전시회 티켓</a><br><sub>사진을 모란디 톤 실크린 판화로 만들어, 첫눈에는 피사체가 보이고 다시 보면 숨은 다른 그림이 드러납니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-026"><img src="./assets/roster/026.jpg" alt="XXD Panel 026 · 살짝 볼록한 모래색 면 · 엠보싱 · 갤러리 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-026"><strong>026</strong> · 살짝 볼록한 모래색 면 · 엠보싱 · 갤러리 포스터</a><br><sub>사진 속 실제 모습을 조용하고 부드러우면서도 한눈에 알아볼 수 있는 기하학적 질서로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-027"><img src="./assets/roster/027.jpg" alt="XXD Panel 027 · 순백 양각 · 종이 엠보싱 · 금박 기념 봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-027"><strong>027</strong> · 순백 양각 · 종이 엠보싱 · 금박 기념 봉투</a><br><sub>사진을 두꺼운 유백색 종이에 동양 박물관풍 얕은 부조로 눌러 찍고, 중요한 곳에만 무광 금색을 살짝 얹습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-028"><img src="./assets/roster/028.jpg" alt="XXD Panel 028 · 두꺼운 사각 받침대 · 아이소메트릭 투영 · 디오라마" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-028"><strong>028</strong> · 두꺼운 사각 받침대 · 아이소메트릭 투영 · 디오라마</a><br><sub>사진을 종이 위에 원본 색으로 그린 아이소메트릭 미니어처 모형으로, 작은 건축 디오라마처럼 옮겨 놓습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-029"><img src="./assets/roster/029.jpg" alt="XXD Panel 029 · 거친 종이 미색 윤곽 · 왁스 파스텔 · 화실 테스트지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-029"><strong>029</strong> · 거친 종이 미색 윤곽 · 왁스 파스텔 · 화실 테스트지</a><br><sub>가로로 깐 저채도 색면 위에 힘을 뺀 왁스 파스텔 손그림으로 사진을 그려 내고, 무심하게 적은 짧은 손글씨 한 줄을 곁들입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-030"><img src="./assets/roster/030.jpg" alt="XXD Panel 030 · 마른 꽃과 가지 · 프레임을 벗어나는 구도 · 표본지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-030"><strong>030</strong> · 마른 꽃과 가지 · 프레임을 벗어나는 구도 · 표본지</a><br><sub>진짜 잎, 꽃잎, 가지, 열매, 씨앗, 풀줄기, 나무껍질로 사진 속 피사체를 다시 짜맞춥니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-031"><img src="./assets/roster/031.jpg" alt="XXD Panel 031 · 거친 원 · 드라이 브러시 실크스크린 · 코튼지 탁본" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-031"><strong>031</strong> · 거친 원 · 드라이 브러시 실크스크린 · 코튼지 탁본</a><br><sub>사진의 숨은 뜻을 먼저 읽고, 이를 정밀한 기하학 구조에 탁본의 거친 질감을 더한 핵심 모티프 하나로 압축합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-032"><img src="./assets/roster/032.jpg" alt="XXD Panel 032 · 글자 속 실루엣 · 글자-그림 일체화 · 보석함 안감" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-032"><strong>032</strong> · 글자 속 실루엣 · 글자-그림 일체화 · 보석함 안감</a><br><sub>사진 속 주 피사체의 핵심 특징을 맞춤 워드마크의 글자 구조에 녹여 넣습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-033"><img src="./assets/roster/033.jpg" alt="XXD Panel 033 · 큰 글자 겹침 · 찢은 종이 콜라주 · 스타일 특집호" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-033"><strong>033</strong> · 큰 글자 겹침 · 찢은 종이 콜라주 · 스타일 특집호</a><br><sub>사진 한 장을 선명하고 진한 색감에 레이어 구분이 뚜렷한 현대 잡지 표지 콜라주로 바꿉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-034"><img src="./assets/roster/034.jpg" alt="XXD Panel 034 · 끊긴 잉크 고무도장 · 별색 오버프린트 · 채집 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-034"><strong>034</strong> · 끊긴 잉크 고무도장 · 별색 오버프린트 · 채집 라벨</a><br><sub>사진을 작은 다색 고무도장 하나로 줄여 찍고, 조용한 필드 노트를 곁들입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-035"><img src="./assets/roster/035.jpg" alt="XXD Panel 035 · 선명한 플라스틱 블록 · 복셀 조립 · 아트토이 박스" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-035"><strong>035</strong> · 선명한 플라스틱 블록 · 복셀 조립 · 아트토이 박스</a><br><sub>사진 속 피사체를 복셀 블록으로 조립해 색감이 선명하고 한눈에 알아볼 수 있는 수집품으로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-036"><img src="./assets/roster/036.jpg" alt="XXD Panel 036 · 연한 수채 번짐 · 연속선 드로잉 · 꽃집 메시지 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-036"><strong>036</strong> · 연한 수채 번짐 · 연속선 드로잉 · 꽃집 메시지 카드</a><br><sub>몇 가닥의 가는 연속선으로 사진 속 관계를 그리고, 투명한 색이 종이 위를 천천히 흐르게 합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-037"><img src="./assets/roster/037.jpg" alt="XXD Panel 037 · 흰 테두리 금선 · 에나멜 채색 · 에코백 핀" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-037"><strong>037</strong> · 흰 테두리 금선 · 에나멜 채색 · 에코백 핀</a><br><sub>여행길 사진을 금선이 흐르는 소장용 에나멜 배지 하나로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-038"><img src="./assets/roster/038.jpg" alt="XXD Panel 038 · 올 풀린 체크 패치 · 아플리케 자수 · 면마 손수건" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-038"><strong>038</strong> · 올 풀린 체크 패치 · 아플리케 자수 · 면마 손수건</a><br><sub>사진과 그 속의 미처 말하지 못한 감정을 따뜻한 손바느질 패치워크·아플리케 자수 그림으로 꿰매 완성합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-039"><img src="./assets/roster/039.jpg" alt="XXD Panel 039 · 긴 실꼬리 · 롱앤쇼트 스티치 자수 · 비단 수틀" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-039"><strong>039</strong> · 긴 실꼬리 · 롱앤쇼트 스티치 자수 · 비단 수틀</a><br><sub>사진에서 가장 남길 만한 모티프 하나만 골라 광택이 살아 있는 명주실로 수놓습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-040"><img src="./assets/roster/040.jpg" alt="XXD Panel 040 · 검은 선 스틱맨 · 실사와 손그림 혼합 · 한 컷 만화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-040"><strong>040</strong> · 검은 선 스틱맨 · 실사와 손그림 혼합 · 한 컷 만화</a><br><sub>사진에서 가장 기억할 만한 실사 피사체를 남기고, 검은 선 스틱맨 몇 명이 그 주변에서 작은 상황극을 펼칩니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-041"><img src="./assets/roster/041.jpg" alt="XXD Panel 041 · 크림색 블록 · 아이소메트릭 재구성 · 발명가 노트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-041"><strong>041</strong> · 크림색 블록 · 아이소메트릭 재구성 · 발명가 노트</a><br><sub>주 피사체와 주제를 담은 은유 하나를 사진에서 끌어내 맑은 색감의 아이소메트릭 연구 도해로 구성합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-042"><img src="./assets/roster/042.jpg" alt="XXD Panel 042 · 공중에 뜬 층 · 아이소메트릭 분해 · 양장본 도판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-042"><strong>042</strong> · 공중에 뜬 층 · 아이소메트릭 분해 · 양장본 도판</a><br><sub>사진 속 피사체를 실제 구조를 따라 층층이 펼쳐, 다시 조립할 수 있는 수채화 연구 도판으로 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-043"><img src="./assets/roster/043.jpg" alt="XXD Panel 043 · 흰 비누 거품 · 정면 평면 촬영 · 암실 현상 트레이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-043"><strong>043</strong> · 흰 비누 거품 · 정면 평면 촬영 · 암실 현상 트레이</a><br><sub>실제 흰 비누 거품으로 어둡고 젖은 평면 위에 사진 속 피사체를 다시 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-044"><img src="./assets/roster/044.jpg" alt="XXD Panel 044 · 주름진 금박 실루엣 · 포일 스탬핑 · 검은 바 메뉴판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-044"><strong>044</strong> · 주름진 금박 실루엣 · 포일 스탬핑 · 검은 바 메뉴판</a><br><sub>사진 속 피사체의 핵심 형태를 어두운 바탕면 위에 얇은 순금 한 겹으로 눌러 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-045"><img src="./assets/roster/045.jpg" alt="XXD Panel 045 · 파스텔 둥근 블록 · 아이소메트릭 재구성 · 디오라마" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-045"><strong>045</strong> · 파스텔 둥근 블록 · 아이소메트릭 재구성 · 디오라마</a><br><sub>블록을 쌓아 사진 속 주 피사체를 둥글고 만져 보고 싶은 부드러운 색의 조형물로 다시 만듭니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-046"><img src="./assets/roster/046.jpg" alt="XXD Panel 046 · 햇살 섬 · 팔레트 나이프 임파스토 · 아이싱 케이크" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-046"><strong>046</strong> · 햇살 섬 · 팔레트 나이프 임파스토 · 아이싱 케이크</a><br><sub>사진을 밝고 생기 넘치며 물감 두께가 만져질 듯한 임파스토 미니어처 풍경으로 다시 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-047"><img src="./assets/roster/047.jpg" alt="XXD Panel 047 · 두툼한 물감 섬 · 아이소메트릭 투영 · 미니어처 모형" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-047"><strong>047</strong> · 두툼한 물감 섬 · 아이소메트릭 투영 · 미니어처 모형</a><br><sub>사진 속 주 피사체를 정교한 아이소메트릭 미니어처 모형으로 바꿔 생동감 있는 임파스토 색면 위에 세웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-048"><img src="./assets/roster/048.jpg" alt="XXD Panel 048 · 반투명 외피 · 다층 절개 · 특허 명세서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-048"><strong>048</strong> · 반투명 외피 · 다층 절개 · 특허 명세서</a><br><sub>사진의 주 피사체를 반투명하게 만들어, 구조 원리를 깔끔하고 투명한 설계도로 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-049"><img src="./assets/roster/049.jpg" alt="XXD Panel 049 · 잉크 덜 묻은 연한 색 · 다색 목판화 · 면 티타월" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-049"><strong>049</strong> · 잉크 덜 묻은 연한 색 · 다색 목판화 · 면 티타월</a><br><sub>사진에서 가장 마음에 남는 부분을 산뜻하고 부드러운 제한된 색의 목판화로 찍어 냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-050"><img src="./assets/roster/050.jpg" alt="XXD Panel 050 · 미스트 블루 · 벡터 평면 채색 · 일본풍 클리어 파일" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-050"><strong>050</strong> · 미스트 블루 · 벡터 평면 채색 · 일본풍 클리어 파일</a><br><sub>사진 한 장 한 장을 그 사진만의 미스트 블루 미니멀 여행 포스터로 그립니다.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>051–100</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-051"><img src="./assets/roster/051.jpg" alt="XXD Panel 051 · 떠 있는 얇은 판 · 겹쳐 쌓은 카드지 · 미니 벽선반" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-051"><strong>051</strong> · 떠 있는 얇은 판 · 겹쳐 쌓은 카드지 · 미니 벽선반</a><br><sub>사진 속 피사체를 가볍고 손에 잡힐 듯한 수작업 종이 공예 미니어처로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-052"><img src="./assets/roster/052.jpg" alt="XXD Panel 052 · 그림자 진 종이 · 레이어드 페이퍼 아트 · 입체 액자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-052"><strong>052</strong> · 그림자 진 종이 · 레이어드 페이퍼 아트 · 입체 액자</a><br><sub>사진 속 세계를 손으로 만든 페이퍼 아트 미니어처로 바꿔 길게 이어진 풍경 띠 위에 살며시 띄웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-053"><img src="./assets/roster/053.jpg" alt="XXD Panel 053 · 끊긴 가는 잉크선 · 부분 포인트 채색 · 여행 수첩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-053"><strong>053</strong> · 끊긴 가는 잉크선 · 부분 포인트 채색 · 여행 수첩</a><br><sub>관찰하며 그린 펜선과 몇 군데 얹은 담채로 사진 속 장면을 기록하고, 딱 알맞은 곳에서 펜을 멈춥니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-054"><img src="./assets/roster/054.jpg" alt="XXD Panel 054 · 흰 테두리 조각 · 종이 오리기 콜라주 · 책상 유리판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-054"><strong>054</strong> · 흰 테두리 조각 · 종이 오리기 콜라주 · 책상 유리판</a><br><sub>기억 한 토막을 중심 장면 하나와 크기가 제각각인 스티커 조각 여섯 개로 나눕니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-055"><img src="./assets/roster/055.jpg" alt="XXD Panel 055 · 연블루 핑크 · 팔레트 나이프 임파스토 · 액자 없는 캔버스" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-055"><strong>055</strong> · 연블루 핑크 · 팔레트 나이프 임파스토 · 액자 없는 캔버스</a><br><sub>사진 속 한 줄기 빛과 동작, 공간 관계를 부드러운 그림 한 점으로 그려 냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-056"><img src="./assets/roster/056.jpg" alt="XXD Panel 056 · 살구 노랑과 회청 색면 · 불투명 과슈 · 음반 속지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-056"><strong>056</strong> · 살구 노랑과 회청 색면 · 불투명 과슈 · 음반 속지</a><br><sub>사진 속 핵심 모티프 하나만 남기고, 아주 넓은 여백 위에 따뜻한 색과 차가운 색의 뚜렷한 대비와 서툰 붓질로 다시 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-057"><img src="./assets/roster/057.jpg" alt="XXD Panel 057 · 계단식 색면 · 축선 그리드 배열 · 구역 계획도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-057"><strong>057</strong> · 계단식 색면 · 축선 그리드 배열 · 구역 계획도</a><br><sub>기하학적 색면과 질서 있는 모자이크로 사진을 고요하고 따뜻한 현대 콜라주로 재구성합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-058"><img src="./assets/roster/058.jpg" alt="XXD Panel 058 · 미스트 블루 아치 · 건축 축선 구도 · 꿈의 도면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-058"><strong>058</strong> · 미스트 블루 아치 · 건축 축선 구도 · 꿈의 도면</a><br><sub>사진이 암시하는 것을 읽어 내고, 엄격한 기하학으로 시적이고 개념적인 풍경을 만들어 냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-059"><img src="./assets/roster/059.jpg" alt="XXD Panel 059 · 연하늘 분홍 노을 · 불투명 과슈 · 잠자리 그림책" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-059"><strong>059</strong> · 연하늘 분홍 노을 · 불투명 과슈 · 잠자리 그림책</a><br><sub>사진 속 못다 한 이야기를 따뜻하고 천진하면서도 영리한 우화 그림책 한 페이지로 그려 냅니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-060"><img src="./assets/roster/060.jpg" alt="XXD Panel 060 · 반쯤 흩어진 실루엣 · 거친 망점 확산 · 철학책 띠지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-060"><strong>060</strong> · 반쯤 흩어진 실루엣 · 거친 망점 확산 · 철학책 띠지</a><br><sub>검은 형태 1~3개와 넓은 여백으로 사진을 조용하고 여운이 남는 한 장의 시각적 사유로 압축합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-061"><img src="./assets/roster/061.jpg" alt="XXD Panel 061 · 연한 색 그림 조각 · 즉흥 레이아웃 · 마음 스크랩북" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-061"><strong>061</strong> · 연한 색 그림 조각 · 즉흥 레이아웃 · 마음 스크랩북</a><br><sub>사진을 종이 위에 흩어져 서로 호응하는 몇 개의 시각적 기억 조각으로 재구성합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-062"><img src="./assets/roster/062.jpg" alt="XXD Panel 062 · 삐뚤빼뚤 검은 선 · 단색 포인트 채색 · 흰 메모장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-062"><strong>062</strong> · 삐뚤빼뚤 검은 선 · 단색 포인트 채색 · 흰 메모장</a><br><sub>삐뚤빼뚤한 검은 선과 원본 사진의 색 하나로 사진 속 가장 기억할 만한 순간을 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-063"><img src="./assets/roster/063.jpg" alt="XXD Panel 063 · 계단식 파스텔 색면 · 부분 픽셀 어긋남 · 니트 도안" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-063"><strong>063</strong> · 계단식 파스텔 색면 · 부분 픽셀 어긋남 · 니트 도안</a><br><sub>사진을 큰 픽셀 윤곽 하나와 부드러운 색면 몇 개 사이에 담긴 작은 은유로 재구성합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-064"><img src="./assets/roster/064.jpg" alt="XXD Panel 064 · 거친 헌 종이 · 찢어 붙인 콜라주 · 말린 꽃 표본첩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-064"><strong>064</strong> · 거친 헌 종이 · 찢어 붙인 콜라주 · 말린 꽃 표본첩</a><br><sub>사진을 시간의 흔적이 담긴 조용하고 불완전한 헌 종이 콜라주 아카이브 한 페이지로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-065"><img src="./assets/roster/065.jpg" alt="XXD Panel 065 · 비스듬한 활자 · 어긋난 오버프린트 · 서점 추천 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-065"><strong>065</strong> · 비스듬한 활자 · 어긋난 오버프린트 · 서점 추천 카드</a><br><sub>검은 선 하나로 골격을 잡고, 사진 속 두 가지 색으로 어긋난 오버프린트를 더한 손그림 선화입니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-066"><img src="./assets/roster/066.jpg" alt="XXD Panel 066 · 삐뚠 선과 짧은 말 · 저채도 평면 채색 · 종이 쪽지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-066"><strong>066</strong> · 삐뚠 선과 짧은 말 · 저채도 평면 채색 · 종이 쪽지</a><br><sub>힘을 뺀 검은 선과 부드러운 평면 채색으로 사진 속 동작과 관계를 담아 동심 어린 작은 이야기로 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-067"><img src="./assets/roster/067.jpg" alt="XXD Panel 067 · 빨강 파랑 크레용 그림 · 떨리는 선화 · 관찰 노트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-067"><strong>067</strong> · 빨강 파랑 크레용 그림 · 떨리는 선화 · 관찰 노트</a><br><sub>빨강과 파랑 두 색 크레용만 쓴 손그림으로 사진 속 재미있는 한 순간을 개인 관찰 노트 한 장에 기록합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-068"><img src="./assets/roster/068.jpg" alt="XXD Panel 068 · 담채와 붉은 도장 · 네거티브 스페이스 구도 · 화선지 편지지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-068"><strong>068</strong> · 담채와 붉은 도장 · 네거티브 스페이스 구도 · 화선지 편지지</a><br><sub>자유로운 먹선과 담채, 넓은 여백을 살려 동양의 시선으로 사진을 다시 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-069"><img src="./assets/roster/069.jpg" alt="XXD Panel 069 · 선명한 사선 띠 · 평붓 드라이 브러시 · 시즌 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-069"><strong>069</strong> · 선명한 사선 띠 · 평붓 드라이 브러시 · 시즌 포스터</a><br><sub>넓은 평붓으로 몇 번 칠해 창 같은 색면을 만들고, 사진 속 피사체가 선명한 색을 띤 채 붓자국 밖으로 걸어 나오게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-070"><img src="./assets/roster/070.jpg" alt="XXD Panel 070 · 밝은 색 넓은 붓자국 · 과슈 임파스토 · 손그림 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-070"><strong>070</strong> · 밝은 색 넓은 붓자국 · 과슈 임파스토 · 손그림 카드</a><br><sub>사진 속 피사체를 넓은 웜 화이트 여백 속에 놓인 작고 밝은 섬처럼 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-071"><img src="./assets/roster/071.jpg" alt="XXD Panel 071 · 사선 손글씨 · 크레용 드라이 터치 · 꽃씨 봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-071"><strong>071</strong> · 사선 손글씨 · 크레용 드라이 터치 · 꽃씨 봉투</a><br><sub>사진을 거의 흰 종이 위에 떠다니는 파스텔 기억 몇 조각으로 바꾸고, 편안한 손글씨 시구를 곁들입니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-072"><img src="./assets/roster/072.jpg" alt="XXD Panel 072 · 맑고 연한 색면 · 부분 소프트 포커스 · 젖빛 유리창" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-072"><strong>072</strong> · 맑고 연한 색면 · 부분 소프트 포커스 · 젖빛 유리창</a><br><sub>사진을 밝은 젖빛 유리 도형들로 추상화해, 어떤 곳은 또렷하고 어떤 곳은 흐릿하게 표현합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-073"><img src="./assets/roster/073.jpg" alt="XXD Panel 073 · 촘촘한 비계 · 아이소메트릭 투영 · 미니어처 공사장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-073"><strong>073</strong> · 촘촘한 비계 · 아이소메트릭 투영 · 미니어처 공사장</a><br><sub>사진을 단면이 보이게 잘리고 비계를 두른 아이소메트릭 미니어처 건축 모형으로 다시 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-074"><img src="./assets/roster/074.jpg" alt="XXD Panel 074 · 둥근 모서리 사각형 · 무광 유사 입체 · 석고 방향제" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-074"><strong>074</strong> · 둥근 모서리 사각형 · 무광 유사 입체 · 석고 방향제</a><br><sub>사진 속 피사체와 분위기를 정면 시점의 둥근 모서리 정사각형 아이콘 하나로 압축해, 무광 질감과 입체적인 깊이감을 살립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-075"><img src="./assets/roster/075.jpg" alt="XXD Panel 075 · 불규칙 담채 · 짙은 크레용 스케치 · 옷장 향기 태그" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-075"><strong>075</strong> · 불규칙 담채 · 짙은 크레용 스케치 · 옷장 향기 태그</a><br><sub>아이보리 수제 종이에 짙은 색 크레용으로 사진 속 가장 기억할 만한 선 하나를 남깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-076"><img src="./assets/roster/076.jpg" alt="XXD Panel 076 · 밝은 크레용 색면 · 겹선 드로잉 · 시집 겉표지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-076"><strong>076</strong> · 밝은 크레용 색면 · 겹선 드로잉 · 시집 겉표지</a><br><sub>거칠고 짙은 색 크레용과 밝은 마카롱 색면으로 사진을 정겨운 여행 기억처럼 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-077"><img src="./assets/roster/077.jpg" alt="XXD Panel 077 · 마카롱 종이 조각 · 페이퍼컷 콜라주 · 아트 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-077"><strong>077</strong> · 마카롱 종이 조각 · 페이퍼컷 콜라주 · 아트 포스터</a><br><sub>사진을 종이 층과 부드러운 그림자, 영문 타이포그래피를 더한 페이퍼컷 여행 잡지 한 페이지로 만듭니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-078"><img src="./assets/roster/078.jpg" alt="XXD Panel 078 · 샴페인 금선 · 레터프레스 깊은 디보싱 · 향수 상자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-078"><strong>078</strong> · 샴페인 금선 · 레터프레스 깊은 디보싱 · 향수 상자</a><br><sub>사진의 핵심 윤곽을 가는 선으로 그려, 따뜻한 아이보리색 코튼지에 샴페인 금박으로 깊이 눌러 넣습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-079"><img src="./assets/roster/079.jpg" alt="XXD Panel 079 · 삐져나온 가는 잉크선 · 펜과 담채 · 화보 편집 시안" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-079"><strong>079</strong> · 삐져나온 가는 잉크선 · 펜과 담채 · 화보 편집 시안</a><br><sub>기하학적 직선과 자유로운 잉크선, 몇 군데 얹은 담채로 사진을 현장에서 그리다 만 듯한 스케치 한 장으로 옮깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-080"><img src="./assets/roster/080.jpg" alt="XXD Panel 080 · 뭉툭한 색면 · 디지털 과슈 평면 채색 · 주방 액자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-080"><strong>080</strong> · 뭉툭한 색면 · 디지털 과슈 평면 채색 · 주방 액자</a><br><sub>부드러운 유기적 형태와 보태니컬 컬러의 과슈로 사진의 분위기와 작은 은유 하나를 넓은 여백에 담습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-081"><img src="./assets/roster/081.jpg" alt="XXD Panel 081 · 밝고 가는 색선 · 리소그래프 인쇄 · 가게 종이 매트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-081"><strong>081</strong> · 밝고 가는 색선 · 리소그래프 인쇄 · 가게 종이 매트</a><br><sub>사진 속 2~4가지 색으로 일정한 굵기의 선을 그려, 사진을 제한된 색으로 인쇄한 나만의 기념 포스터로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-082"><img src="./assets/roster/082.jpg" alt="XXD Panel 082 · 수채 구름 받침대 · 아이소메트릭 투영 · 보드게임판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-082"><strong>082</strong> · 수채 구름 받침대 · 아이소메트릭 투영 · 보드게임판</a><br><sub>사진 속 단 하나의 주인공이 불규칙한 수채 얼룩에서 서툴고 귀여운 입체적인 모습으로 오뚝 섭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-083"><img src="./assets/roster/083.jpg" alt="XXD Panel 083 · 크레용 꼬마 괴물 · 서툰 낙서 · 드립백 커피" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-083"><strong>083</strong> · 크레용 꼬마 괴물 · 서툰 낙서 · 드립백 커피</a><br><sub>사진 속 피사체 하나만 남겨 가장 웃긴 구석을 일부러 못생기고 어설프게 그리지만, 한눈에 알아볼 수 있습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-084"><img src="./assets/roster/084.jpg" alt="XXD Panel 084 · 먹빛 가는 선 · 밀도 점묘 · 허브티 틴캔" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-084"><strong>084</strong> · 먹빛 가는 선 · 밀도 점묘 · 허브티 틴캔</a><br><sub>기하학적인 가는 선과 밀도를 달리한 작은 점으로 사진을 한 편의 조용한 도시 에세이처럼 그려냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-085"><img src="./assets/roster/085.jpg" alt="XXD Panel 085 · 펠트와 종이 카드 · 수제 미니어처 · 스톱모션 세트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-085"><strong>085</strong> · 펠트와 종이 카드 · 수제 미니어처 · 스톱모션 세트</a><br><sub>점토, 펠트, 손으로 자른 종이, 끈으로 사진 속 장면을 작은 수제 무대로 만들어 넓은 여백 위에 놓습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-086"><img src="./assets/roster/086.jpg" alt="XXD Panel 086 · 잉크 끊긴 큰 글씨 · 색 줄인 실크스크린 · 벽보" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-086"><strong>086</strong> · 잉크 끊긴 큰 글씨 · 색 줄인 실크스크린 · 벽보</a><br><sub>사진 속 핵심 정보 3–5개만 남겨, 여백을 앞세우고 색 수를 줄인 실크스크린 판화로 찍어 냅니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-087"><img src="./assets/roster/087.jpg" alt="XXD Panel 087 · 주홍 기하학 그물 · 노드 매핑 · 수작업 스트링 아트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-087"><strong>087</strong> · 주홍 기하학 그물 · 노드 매핑 · 수작업 스트링 아트</a><br><sub>사진을 압정 하나하나로 풀어내고 주홍색 면실로 이어, 관계가 눈에 보이는 지도로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-088"><img src="./assets/roster/088.jpg" alt="XXD Panel 088 · 글자와 점 형상 · 해체적 타이포그래피 · 활자 견본" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-088"><strong>088</strong> · 글자와 점 형상 · 해체적 타이포그래피 · 활자 견본</a><br><sub>글자와 문장부호, 점 배열로 사진 속 주인공을 짜 맞춰 멀리서는 그림으로 보이지만 가까이서는 온통 글자입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-089"><img src="./assets/roster/089.jpg" alt="XXD Panel 089 · 색연필 소품 · 분산 배치 구도 · 휴대용 스케치북" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-089"><strong>089</strong> · 색연필 소품 · 분산 배치 구도 · 휴대용 스케치북</a><br><sub>사진을 주인공 하나와 작은 일상 소품 몇 개로 쪼개, 여유로운 개인 다이어리 한 페이지로 꾸밉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-090"><img src="./assets/roster/090.jpg" alt="XXD Panel 090 · 종이 가득 궤도 점선 · 도식적 추상 · 연구 노트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-090"><strong>090</strong> · 종이 가득 궤도 점선 · 도식적 추상 · 연구 노트</a><br><sub>사진 속 대상을 그리는 대신, 그 이면의 관계와 의미를 시각적 생각 지도로 그려 냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-091"><img src="./assets/roster/091.jpg" alt="XXD Panel 091 · 단색 파란 연필 · 크로스 해칭 · 주머니 스케치북" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-091"><strong>091</strong> · 단색 파란 연필 · 크로스 해칭 · 주머니 스케치북</a><br><sub>파란 연필 한 자루만으로 사진을 옮기되, 충분히 관찰했다 싶으면 손을 떼는 여행 스케치 한 장을 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-092"><img src="./assets/roster/092.jpg" alt="XXD Panel 092 · 검은 잉크 덩어리 · 크로스 해칭 · 신문 삽화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-092"><strong>092</strong> · 검은 잉크 덩어리 · 크로스 해칭 · 신문 삽화</a><br><sub>사진을 느슨한 윤곽선과 다양한 해칭, 넓은 여백을 살린 흑백 펜 선화로 그려 냅니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-093"><img src="./assets/roster/093.jpg" alt="XXD Panel 093 · 대비 색면 · 무광 과슈 평면 채색 · 아트 퍼즐 상자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-093"><strong>093</strong> · 대비 색면 · 무광 과슈 평면 채색 · 아트 퍼즐 상자</a><br><sub>사진을 밝고 무광 질감의 모더니즘 기하 색면으로 압축하고, 가장자리에 손그림 느낌을 살짝 남깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-094"><img src="./assets/roster/094.jpg" alt="XXD Panel 094 · 꽃무늬 테두리 · 2색 오버프린트 · 옛 책 권두화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-094"><strong>094</strong> · 꽃무늬 테두리 · 2색 오버프린트 · 옛 책 권두화</a><br><sub>사진을 가는 먹선과 한 가지 별색, 넓은 여백을 살린 옛 책 삽화로 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-095"><img src="./assets/roster/095.jpg" alt="XXD Panel 095 · 검은 선과 빨간 표시 · 별색 기술 선화 · 부품 목록" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-095"><strong>095</strong> · 검은 선과 빨간 표시 · 별색 기술 선화 · 부품 목록</a><br><sub>검은색 기술 선화와 빨간 별색, 작은 도해 몇 개로 사진 속 대상을 알기 쉽게 설명합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-096"><img src="./assets/roster/096.jpg" alt="XXD Panel 096 · 색지 위 검정 잉크 · 크로스 해칭 · 무선 교신 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-096"><strong>096</strong> · 색지 위 검정 잉크 · 크로스 해칭 · 무선 교신 카드</a><br><sub>사진을 타자기로 글씨를 치고 복사해 실제로 부쳐 보낸 듯한 오래된 QSL 무선 교신 카드로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-097"><img src="./assets/roster/097.jpg" alt="XXD Panel 097 · 삐뚠 글씨와 검은 선 · 2색 별색 인쇄 · 우편주문서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-097"><strong>097</strong> · 삐뚠 글씨와 검은 선 · 2색 별색 인쇄 · 우편주문서</a><br><sub>사진을 쓸모 있고 살짝 우스운, 오래된 설명 카드 같은 2색 도해로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-098"><img src="./assets/roster/098.jpg" alt="XXD Panel 098 · 맑은 수채화 · 느슨한 검은 선화 · 손그림 우정 수첩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-098"><strong>098</strong> · 맑은 수채화 · 느슨한 검은 선화 · 손그림 우정 수첩</a><br><sub>사진을 밝고 느슨하며 일부러 완벽하지 않은 그림책 한 페이지로 다시 풀어내요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-099"><img src="./assets/roster/099.jpg" alt="XXD Panel 099 · 도트 글자 · 굵은 선의 평면 채색 · 수제 맥주 캔 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-099"><strong>099</strong> · 도트 글자 · 굵은 선의 평면 채색 · 수제 맥주 캔 라벨</a><br><sub>사진 속 주인공을 기억에 남는 마스코트로 디자인하고, 뒤에는 초대형 글자 한 줄을 배경으로 깔아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-100"><img src="./assets/roster/100.jpg" alt="XXD Panel 100 · 짙은 색면 · 오일 파스텔 드라이 터치 · 마켓 에코백" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-100"><strong>100</strong> · 짙은 색면 · 오일 파스텔 드라이 터치 · 마켓 에코백</a><br><sub>사진을 크레용 알갱이와 생활감이 살아 있는 소박하고 서툰 민예 이야기로 풀어내요.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>101–150</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-101"><img src="./assets/roster/101.jpg" alt="XXD Panel 101 · 아홉 칸 속 소품 · 크레용 낙서 · 다이어리 한 쪽" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-101"><strong>101</strong> · 아홉 칸 속 소품 · 크레용 낙서 · 다이어리 한 쪽</a><br><sub>사진 한 장에서 기억에 남을 작은 낙서 아홉 개를 뽑아 개인 다이어리 한 페이지처럼 펼쳐 놓아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-102"><img src="./assets/roster/102.jpg" alt="XXD Panel 102 · 큰 영문 제목 · 기하학적 평면 채색 · 영화제 키 비주얼" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-102"><strong>102</strong> · 큰 영문 제목 · 기하학적 평면 채색 · 영화제 키 비주얼</a><br><sub>사진을 맑고 차분하면서도 은근히 생기 있는 기하학적 형태 하나로 다듬어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-103"><img src="./assets/roster/103.jpg" alt="XXD Panel 103 · 거친 테두리 색면 · 종이 오리기 콜라주 · 거리 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-103"><strong>103</strong> · 거친 테두리 색면 · 종이 오리기 콜라주 · 거리 포스터</a><br><sub>사진을 선명한 큰 색면과 거친 손그림 선으로 나눠 추상화로 다시 조합합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-104"><img src="./assets/roster/104.jpg" alt="XXD Panel 104 · 밝은 곡선 고리 · 하프톤 인쇄 · 독립 소식지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-104"><strong>104</strong> · 밝은 곡선 고리 · 하프톤 인쇄 · 독립 소식지</a><br><sub>사진을 하프톤 망점으로 이루어진 형태와 몇 줄의 색 선, 고요한 여백으로 정제해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-105"><img src="./assets/roster/105.jpg" alt="XXD Panel 105 · 거칠게 찢은 종이 · 리소그래프 인쇄 · 유치원 게시판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-105"><strong>105</strong> · 거칠게 찢은 종이 · 리소그래프 인쇄 · 유치원 게시판</a><br><sub>사진에서 가장 아름다운 순간만 골라 고요하고 미니멀한 종이 콜라주로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-106"><img src="./assets/roster/106.jpg" alt="XXD Panel 106 · 파스텔 큰 격자 · 제한 색상 픽셀 아트 · 십자수 도안" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-106"><strong>106</strong> · 파스텔 큰 격자 · 제한 색상 픽셀 아트 · 십자수 도안</a><br><sub>사진에서 핵심 형태 두세 개만 남기고 덜어낸 뒤, 부드러운 파스텔 픽셀로 다시 기억해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-107"><img src="./assets/roster/107.jpg" alt="XXD Panel 107 · 문장 속 옅은 색면 · 단어 대신 그림 · 그림 퍼즐 페이지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-107"><strong>107</strong> · 문장 속 옅은 색면 · 단어 대신 그림 · 그림 퍼즐 페이지</a><br><sub>사진 속 꽃과 창, 길과 바람을 작은 그림으로 그려 문장 속 낱말을 대신하고, 읽히는 짧은 시로 엮어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-108"><img src="./assets/roster/108.jpg" alt="XXD Panel 108 · 손으로 오린 종이 · 실크스크린 오버프린트 · 현대식 세화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-108"><strong>108</strong> · 손으로 오린 종이 · 실크스크린 오버프린트 · 현대식 세화</a><br><sub>사진에서 가장 알아보기 쉬운 형태를 골라 조용한 민예풍 색종이 콜라주로 오려 붙여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-109"><img src="./assets/roster/109.jpg" alt="XXD Panel 109 · 부드러운 큰 색면 · 기하학적 콜라주 구성 · 하드커버 노트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-109"><strong>109</strong> · 부드러운 큰 색면 · 기하학적 콜라주 구성 · 하드커버 노트</a><br><sub>사진을 큼직한 덩어리 몇 개로 나눈 뒤, 부드러운 색으로 다시 조립해 알아보기 쉬운 형태를 만들어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-110"><img src="./assets/roster/110.jpg" alt="XXD Panel 110 · 실사 조각 · 두툼한 아크릴 테두리 · 여행 루트 지도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-110"><strong>110</strong> · 실사 조각 · 두툼한 아크릴 테두리 · 여행 루트 지도</a><br><sub>사진 속 기억해 둘 만한 작은 물건들을 경로와 여백이 살아 있는 생활 지도로 정리합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-111"><img src="./assets/roster/111.jpg" alt="XXD Panel 111 · 올 풀린 면마 천 · 굵은 러닝 스티치 · 패브릭 벽걸이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-111"><strong>111</strong> · 올 풀린 면마 천 · 굵은 러닝 스티치 · 패브릭 벽걸이</a><br><sub>사진 속 오래 기억하고 싶은 장면을 따뜻한 패브릭 콜라주로 꿰매 담아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-112"><img src="./assets/roster/112.jpg" alt="XXD Panel 112 · 거친 가로 색띠 · 크레용 손그림 · 수제 종이 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-112"><strong>112</strong> · 거친 가로 색띠 · 크레용 손그림 · 수제 종이 카드</a><br><sub>가장자리가 불규칙한 색면 하나가 금빛을 살짝 머금은 작고 고요한 기억을 받쳐 줘요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-113"><img src="./assets/roster/113.jpg" alt="XXD Panel 113 · 조개껍데기 타일 · 픽셀 그리드 콜라주 · 전시용 소재 보드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-113"><strong>113</strong> · 조개껍데기 타일 · 픽셀 그리드 콜라주 · 전시용 소재 보드</a><br><sub>조개껍데기 네모 조각 200개 미만으로 사진의 중심 대상을 짜 맞추고, 가장자리는 여백 속으로 서서히 흩어지게 해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-114"><img src="./assets/roster/114.jpg" alt="XXD Panel 114 · 마른 크레용 자국 · 손으로 찢은 콜라주 · 여행 스크랩북" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-114"><strong>114</strong> · 마른 크레용 자국 · 손으로 찢은 콜라주 · 여행 스크랩북</a><br><sub>사진을 종이의 숨결이 느껴지는 파스텔 스크랩북 낙서 콜라주로 다시 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-115"><img src="./assets/roster/115.jpg" alt="XXD Panel 115 · 찢은 색종이 띠 · 파스텔 손그림 · 손수 만든 선물 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-115"><strong>115</strong> · 찢은 색종이 띠 · 파스텔 손그림 · 손수 만든 선물 카드</a><br><sub>사진에 담긴 핵심 기억을 빈티지 종이 위에 작은 파스텔 낙서 도장으로 그려냅니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-116"><img src="./assets/roster/116.jpg" alt="XXD Panel 116 · 파스텔 낙서 · 타자기 글자 배치 · 꽃다발 메모 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-116"><strong>116</strong> · 파스텔 낙서 · 타자기 글자 배치 · 꽃다발 메모 카드</a><br><sub>아주 옅은 종이 위에 굵고 입자감이 도드라지는 색 크레용 선으로 사진의 또렷한 윤곽을 남깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-117"><img src="./assets/roster/117.jpg" alt="XXD Panel 117 · 비스듬한 글씨와 선 · 옅은 파스텔 콜라주 · 서점 종이봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-117"><strong>117</strong> · 비스듬한 글씨와 선 · 옅은 파스텔 콜라주 · 서점 종이봉투</a><br><sub>사진에서 시선을 붙드는 요소 하나를 잡아, 가는 선과 옅은 채색으로 여백이 넉넉한 그림을 새로 구성해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-118"><img src="./assets/roster/118.jpg" alt="XXD Panel 118 · 회색 연필에 색 한 점 · 비대칭 구도 · 서점 책 포장지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-118"><strong>118</strong> · 회색 연필에 색 한 점 · 비대칭 구도 · 서점 책 포장지</a><br><sub>사진에서 기억할 만한 관계를 남기고, 연필과 넓은 여백으로 구도를 다시 짜요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-119"><img src="./assets/roster/119.jpg" alt="XXD Panel 119 · 조각천 정물 · 홈질 아플리케 · 리넨 조임끈 파우치" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-119"><strong>119</strong> · 조각천 정물 · 홈질 아플리케 · 리넨 조임끈 파우치</a><br><sub>천 조각 몇 장과 바느질 자국으로 사진 속 가장 따뜻한 기억을 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-120"><img src="./assets/roster/120.jpg" alt="XXD Panel 120 · 삐져나온 보조선 · 건축 투시 드로잉 · 설계 스케치북" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-120"><strong>120</strong> · 삐져나온 보조선 · 건축 투시 드로잉 · 설계 스케치북</a><br><sub>사진에 담긴 공간의 기억을 여백이 넉넉한 건축 콘셉트 스케치로 옮깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-121"><img src="./assets/roster/121.jpg" alt="XXD Panel 121 · 굵은 크레용 채색 · 어긋난 글과 그림 · 반접이 인사 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-121"><strong>121</strong> · 굵은 크레용 채색 · 어긋난 글과 그림 · 반접이 인사 카드</a><br><sub>일상 사진 속 작은 감정을 넉넉한 여백과 그림·글의 조화가 돋보이는 생활 일러스트로 그려요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-122"><img src="./assets/roster/122.jpg" alt="XXD Panel 122 · 비스듬한 빨간 손글씨 · 하프톤 인쇄 · 복사한 공연 프로그램" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-122"><strong>122</strong> · 비스듬한 빨간 손글씨 · 하프톤 인쇄 · 복사한 공연 프로그램</a><br><sub>사진 속 주제를 검정과 회색 하프톤 망점으로 표현한 작은 그림으로 바꾸고, 옆에는 빨간 손글씨 한 줄만 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-123"><img src="./assets/roster/123.jpg" alt="XXD Panel 123 · 빨강과 파랑 사선 · 색연필 크로스 해칭 · 코튼지 시화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-123"><strong>123</strong> · 빨강과 파랑 사선 · 색연필 크로스 해칭 · 코튼지 시화</a><br><sub>사진 속 대상을 빨강과 파랑 색연필, 각진 선으로 다시 그려 작지만 팽팽한 느낌의 손그림으로 완성해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-124"><img src="./assets/roster/124.jpg" alt="XXD Panel 124 · 올 풀린 천 조각 · 아플리케 자수 · 그림책 한 쪽" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-124"><strong>124</strong> · 올 풀린 천 조각 · 아플리케 자수 · 그림책 한 쪽</a><br><sub>큼직한 천 조각 몇 장과 몇 땀의 바느질로 사진 속 대상을 이어 붙여 따뜻한 아플리케 그림을 만들어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-125"><img src="./assets/roster/125.jpg" alt="XXD Panel 125 · 삐뚤빼뚤 손글씨 · 오일 파스텔 드라이 터치 · 탁상 달력" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-125"><strong>125</strong> · 삐뚤빼뚤 손글씨 · 오일 파스텔 드라이 터치 · 탁상 달력</a><br><sub>소박한 크레용과 오일 파스텔로 사진 속 주인공을 그려, 선명한 색 하나로 포인트를 준 작은 그림책 그림을 만들어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-126"><img src="./assets/roster/126.jpg" alt="XXD Panel 126 · 찢은 종이 위 소품 · 비대칭 구도 · 침대맡 메모" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-126"><strong>126</strong> · 찢은 종이 위 소품 · 비대칭 구도 · 침대맡 메모</a><br><sub>사진을 우표만 한 크기의 수채화와 찢은 종이 콜라주로 표현해 넓은 수제 종이의 여백 위에 놓아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-127"><img src="./assets/roster/127.jpg" alt="XXD Panel 127 · 찢긴 사진 조각 · 혼합 매체 콜라주 · 액자용 프린트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-127"><strong>127</strong> · 찢긴 사진 조각 · 혼합 매체 콜라주 · 액자용 프린트</a><br><sub>사진을 건축가의 연구 노트처럼 작은 콜라주로 만들고, 구조선 몇 개와 손글씨 주석을 더합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-128"><img src="./assets/roster/128.jpg" alt="XXD Panel 128 · 금테 원형 배지 · 유선칠보 · 작은 옷깃 핀" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-128"><strong>128</strong> · 금테 원형 배지 · 유선칠보 · 작은 옷깃 핀</a><br><sub>사진을 둥근 에나멜 기념 메달에 담고 우아한 세리프체 몇 줄을 더해, 미니멀한 여행 포스터처럼 완성해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-129"><img src="./assets/roster/129.jpg" alt="XXD Panel 129 · 번진 큰 원 · 번지는 색면 · 서재의 작은 정사각 그림" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-129"><strong>129</strong> · 번진 큰 원 · 번지는 색면 · 서재의 작은 정사각 그림</a><br><sub>사진을 동양적인 실루엣 기호로 바꾸고, 가장자리가 부드럽게 번져 빛나는 커다란 단색 도형을 곁들여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-130"><img src="./assets/roster/130.jpg" alt="XXD Panel 130 · 흑회색 망점 블록 · 다각형 절면 · 갤러리 실크스크린" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-130"><strong>130</strong> · 흑회색 망점 블록 · 다각형 절면 · 갤러리 실크스크린</a><br><sub>사진 속 대상을 검정·흰색·회색의 경계가 또렷한 기하학적 면으로 나누고, 강조색을 한두 군데 더해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-131"><img src="./assets/roster/131.jpg" alt="XXD Panel 131 · 거친 검은 테두리 · 실사 콜라주 · 기숙사 코르크판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-131"><strong>131</strong> · 거친 검은 테두리 · 실사 콜라주 · 기숙사 코르크판</a><br><sub>사진 조각을 작은 무리로 모아 흰 종이에 붙이고, 굵은 검은 손그림 테두리와 낙서를 조금 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-132"><img src="./assets/roster/132.jpg" alt="XXD Panel 132 · 반쪽 여백 풍경 · 펜과 담채 · 여관의 굿나이트 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-132"><strong>132</strong> · 반쪽 여백 풍경 · 펜과 담채 · 여관의 굿나이트 카드</a><br><sub>손이 떨린 듯한 펜 선과 따뜻한 담채 몇 획으로 사진을 우표만 한 도시 스케치로 옮겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-133"><img src="./assets/roster/133.jpg" alt="XXD Panel 133 · 옅은 색 원의 겹침 · 점각 판화 · 향수 시향지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-133"><strong>133</strong> · 옅은 색 원의 겹침 · 점각 판화 · 향수 시향지</a><br><sub>사진의 주제를 한 가지 색의 반투명한 형태 여러 개로 겹쳐 오버프린트하고, 겹친 곳은 짙게, 촘촘한 점각으로 입체감을 살려요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-134"><img src="./assets/roster/134.jpg" alt="XXD Panel 134 · 하단 넓은 색 띠 · 파스텔 드라이 터치 · 인사 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-134"><strong>134</strong> · 하단 넓은 색 띠 · 파스텔 드라이 터치 · 인사 카드</a><br><sub>위쪽은 넓게 비워 두고 가운데에는 작은 이야기 소재를 놓았어요. 아래쪽에는 여러 색이 섞인 넓은 색 띠를 깔아 그림책 한 페이지처럼 보여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-135"><img src="./assets/roster/135.jpg" alt="XXD Panel 135 · 기울인 드라이 브러시 글자 · 제한 별색 · 언더 공연 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-135"><strong>135</strong> · 기울인 드라이 브러시 글자 · 제한 별색 · 언더 공연 포스터</a><br><sub>거친 손그림 선화와 사진에서 고른 몇 가지 대비되는 별색, 인쇄 입자감으로 사진을 스트리트 진 포스터로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-136"><img src="./assets/roster/136.jpg" alt="XXD Panel 136 · 띄엄띄엄 따뜻한 색 소품 · 캔버스 아크릴화 · 침대맡 그림" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-136"><strong>136</strong> · 띄엄띄엄 따뜻한 색 소품 · 캔버스 아크릴화 · 침대맡 그림</a><br><sub>사진을 소박한 초현실주의 캔버스 그림으로 다시 풀어, 엉뚱하지만 정확한 장면의 관계를 남겨요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-137"><img src="./assets/roster/137.jpg" alt="XXD Panel 137 · 롤러로 민 거친 원 · 에칭 선화 · 갤러리 벽걸이 달력" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-137"><strong>137</strong> · 롤러로 민 거친 원 · 에칭 선화 · 갤러리 벽걸이 달력</a><br><sub>가느다란 에칭 선으로 아주 작은 대상을 그리고, 거친 인쇄 색면을 한두 개 겹쳐요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-138"><img src="./assets/roster/138.jpg" alt="XXD Panel 138 · 흰 종이에 색 한 점 · 종이 부조 · 떡차 포장지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-138"><strong>138</strong> · 흰 종이에 색 한 점 · 종이 부조 · 떡차 포장지</a><br><sub>손으로 만든 코튼지의 주름과 압인, 층을 낸 종이 표현으로 사진을 흰 종이 위의 작은 종이 부조로 만들어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-139"><img src="./assets/roster/139.jpg" alt="XXD Panel 139 · 가느다란 가로세로선 · 플로터 드로잉 · 모눈종이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-139"><strong>139</strong> · 가느다란 가로세로선 · 플로터 드로잉 · 모눈종이</a><br><sub>사진을 아주 가느다란 가로세로선이 촘촘히 놓인 작은 영역으로 인코딩해요. 멀리서는 추상적인 구조로 보이고, 가까이서야 원래 피사체가 어렴풋이 보여요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-140"><img src="./assets/roster/140.jpg" alt="XXD Panel 140 · 거친 색덩이 · 오일 파스텔 드라이 터치 · 과자 상자 속지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-140"><strong>140</strong> · 거친 색덩이 · 오일 파스텔 드라이 터치 · 과자 상자 속지</a><br><sub>사진을 흰 종이 한가운데 작은 과슈·오일 파스텔 그림으로 압축해, 오래 간직하고 싶은 기억처럼 담아내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-141"><img src="./assets/roster/141.jpg" alt="XXD Panel 141 · 가는 검은 떨림선 · 부분 포인트 채색 · 새하얀 봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-141"><strong>141</strong> · 가는 검은 떨림선 · 부분 포인트 채색 · 새하얀 봉투</a><br><sub>가늘고 살짝 떨리는 손그림 선 몇 가닥으로 사진 속 주제를 그려내고, 주변은 거의 온통 여백으로 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-142"><img src="./assets/roster/142.jpg" alt="XXD Panel 142 · 프레임을 벗어난 큰 글자 · 문자 마스크 · 전시장 휘장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-142"><strong>142</strong> · 프레임을 벗어난 큰 글자 · 문자 마스크 · 전시장 휘장</a><br><sub>사진에서 단어 하나를 뽑아 길게 늘인 글자 형태 안에 주제를 담아, 글자와 이미지가 하나로 어우러지게 해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-143"><img src="./assets/roster/143.jpg" alt="XXD Panel 143 · 색색의 글자 윤곽 · 타이포 일러스트 · 유리 액자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-143"><strong>143</strong> · 색색의 글자 윤곽 · 타이포 일러스트 · 유리 액자</a><br><sub>사진에서 뽑아낸 단어로 피사체의 윤곽과 명암을 만드는 방식이라, 멀리서는 그림이고 가까이서는 온통 글자입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-144"><img src="./assets/roster/144.jpg" alt="XXD Panel 144 · 단색 큰 원 · 도지 반전 · 커피 컵받침" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-144"><strong>144</strong> · 단색 큰 원 · 도지 반전 · 커피 컵받침</a><br><sub>사진 속 피사체를 가는 선화와 기하학적 색면 하나로 다시 그려요. 색면 안쪽은 흰색으로 비우고, 테두리 밖으로 나온 부분은 다시 선으로 표현해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-145"><img src="./assets/roster/145.jpg" alt="XXD Panel 145 · 닳은 큰 세리프 글자 · 조각판 해칭 · 빈티지 주류 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-145"><strong>145</strong> · 닳은 큰 세리프 글자 · 조각판 해칭 · 빈티지 주류 라벨</a><br><sub>사진을 조각판식 해칭과 점각, 하프톤 망점으로 표현해 몇 가지 별색을 겹쳐 찍은 복고풍 작은 풍경으로 만들어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-146"><img src="./assets/roster/146.jpg" alt="XXD Panel 146 · 세밀한 새김선 · 제한된 색의 평면 채색 · 스카프 시안" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-146"><strong>146</strong> · 세밀한 새김선 · 제한된 색의 평면 채색 · 스카프 시안</a><br><sub>정교한 새김선과 몇 가지 산뜻한 평면 채색으로 사진 속 대상을 실크 스카프 프린트 같은 박물학 모티프로 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-147"><img src="./assets/roster/147.jpg" alt="XXD Panel 147 · 밥과 김으로 만든 그림 · 식재료 재질 치환 · 편의점 도시락" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-147"><strong>147</strong> · 밥과 김으로 만든 그림 · 식재료 재질 치환 · 편의점 도시락</a><br><sub>사진 속 모든 것을 식재료로 바꿔 투명한 편의점 도시락 용기에 담고, 위에서 내려다본 상품 사진으로 촬영해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-148"><img src="./assets/roster/148.jpg" alt="XXD Panel 148 · 찢은 사진 조각 · 혼합 매체 콜라주 · 여행 스크랩북" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-148"><strong>148</strong> · 찢은 사진 조각 · 혼합 매체 콜라주 · 여행 스크랩북</a><br><sub>사진 조각과 메모지, 테이프, 티켓, 손글씨를 엮어 여백이 넉넉한 사적인 일기 한 페이지로 만들어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-149"><img src="./assets/roster/149.jpg" alt="XXD Panel 149 · 찢은 종이 바탕 · 크레용 질감 채색 · 일러스트 폰케이스" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-149"><strong>149</strong> · 찢은 종이 바탕 · 크레용 질감 채색 · 일러스트 폰케이스</a><br><sub>종이 결과 크레용 입자가 살아 있는 큰 색면으로 사진 속 대상을 종이 오리기 콜라주처럼 다시 구성해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-150"><img src="./assets/roster/150.jpg" alt="XXD Panel 150 · 거친 단색 조각 · 레트로 종이 콜라주 · 양장 에세이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-150"><strong>150</strong> · 거친 단색 조각 · 레트로 종이 콜라주 · 양장 에세이</a><br><sub>색종이 몇 장을 오려 만든 실루엣과 기하학적·유기적 형태로 사진을 미드센추리 모던풍의 작은 종이 오리기 콜라주로 바꿔요.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>151–200</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-151"><img src="./assets/roster/151.jpg" alt="XXD Panel 151 · 밝고 둥근 색면 · 서툰 평면 손그림 · 테이크아웃 핫음료 컵" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-151"><strong>151</strong> · 밝고 둥근 색면 · 서툰 평면 손그림 · 테이크아웃 핫음료 컵</a><br><sub>평면 색면과 삐뚤빼뚤한 손그림 선으로 사진에서 가장 개성 있는 부분만 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-152"><img src="./assets/roster/152.jpg" alt="XXD Panel 152 · 넓은 단색 띠 · 종이 오리기 콜라주 · 종이 조각 무대" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-152"><strong>152</strong> · 넓은 단색 띠 · 종이 오리기 콜라주 · 종이 조각 무대</a><br><sub>사진 속 주요 형태를 몇 장의 종이 조각으로 오려 아래를 가로지르는 단색 띠 위에 붙여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-153"><img src="./assets/roster/153.jpg" alt="XXD Panel 153 · 초록 잉크 별 문구 · 단색 선화 · 모눈 메모패드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-153"><strong>153</strong> · 초록 잉크 별 문구 · 단색 선화 · 모눈 메모패드</a><br><sub>초록 수성펜 한 자루로 모눈종이에 사진 속 주인공을 툭 그린 듯한 그림이에요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-154"><img src="./assets/roster/154.jpg" alt="XXD Panel 154 · 작은 격자 장면 · 제한 팔레트 픽셀 아트 · 게임 엔딩 화면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-154"><strong>154</strong> · 작은 격자 장면 · 제한 팔레트 픽셀 아트 · 게임 엔딩 화면</a><br><sub>사진 속 주인공을 작은 복고풍 16비트 픽셀 그림으로 만들고, 주변에 넓은 여백을 둬요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-155"><img src="./assets/roster/155.jpg" alt="XXD Panel 155 · 떠 있는 거리 모퉁이 · 펜과 담채 · 건축 제안도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-155"><strong>155</strong> · 떠 있는 거리 모퉁이 · 펜과 담채 · 건축 제안도</a><br><sub>사진을 1점 투시의 펜 선화로 옮긴 뒤, 아주 옅은 수채화를 한 겹 가볍게 얹어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-156"><img src="./assets/roster/156.jpg" alt="XXD Panel 156 · 거친 투톤 잉크 덩어리 · 어긋난 겹침 인쇄 · 시집 뒤표지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-156"><strong>156</strong> · 거친 투톤 잉크 덩어리 · 어긋난 겹침 인쇄 · 시집 뒤표지</a><br><sub>사진 속 주인공을 잉크 두 색만 써서, 살짝 어긋난 2색 오버프린트 느낌의 작은 삽화로 표현해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-157"><img src="./assets/roster/157.jpg" alt="XXD Panel 157 · 얼룩진 먹자국 · 금석문 탁본 · 비석 탁본 한 장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-157"><strong>157</strong> · 얼룩진 먹자국 · 금석문 탁본 · 비석 탁본 한 장</a><br><sub>사진 속 주인공을 오래된 석각 탁본으로 바꾸고, 얼룩지고 군데군데 닳은 먹빛이 넓은 종이 위에 고요히 놓이게 해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-158"><img src="./assets/roster/158.jpg" alt="XXD Panel 158 · 미완성 연필 스케치 · 혼합 매체 콜라주 · 화실 스케치 봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-158"><strong>158</strong> · 미완성 연필 스케치 · 혼합 매체 콜라주 · 화실 스케치 봉투</a><br><sub>찢은 책 페이지와 신문 조각, 힘을 뺀 연필선으로 사진 속 주인공을 작은 종이 작품으로 엮어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-159"><img src="./assets/roster/159.jpg" alt="XXD Panel 159 · 기호 실루엣 · 비트맵 래스터화 · 옛날 팩스 용지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-159"><strong>159</strong> · 기호 실루엣 · 비트맵 래스터화 · 옛날 팩스 용지</a><br><sub>문자와 도트 매트릭스, 하프톤 망점으로 사진 속 주인공을 다시 그려 내고, 이미지와 맞물리는 비트맵 제목을 더해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-160"><img src="./assets/roster/160.jpg" alt="XXD Panel 160 · 끊긴 가는 먹선 · 투명 수채 · 여행 스케치북" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-160"><strong>160</strong> · 끊긴 가는 먹선 · 투명 수채 · 여행 스케치북</a><br><sub>느슨한 먹선 몇 가닥과 투명한 수채 물감 몇 번으로 사진 속 주인공을 작은 펜 담채화로 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-161"><img src="./assets/roster/161.jpg" alt="XXD Panel 161 · 거친 수채 색면 · 프레임을 벗어나는 구도 · 화실 색채 시안" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-161"><strong>161</strong> · 거친 수채 색면 · 프레임을 벗어나는 구도 · 화실 색채 시안</a><br><sub>흰 종이 한가운데 손으로 칠한 작은 색면을 또 하나의 캔버스처럼 두고, 주인공은 그 안에 자리 잡으면서 가장자리 밖으로 살짝 나와요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-162"><img src="./assets/roster/162.jpg" alt="XXD Panel 162 · 넓은 흰 테두리 · 오일 파스텔 평면 채색 · 수제 종이 인형" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-162"><strong>162</strong> · 넓은 흰 테두리 · 오일 파스텔 평면 채색 · 수제 종이 인형</a><br><sub>사진 속 주인공을 크레용 질감의 아기자기한 그림책 그림으로 그리고, 뒤에 손으로 오린 흰 종이를 덧대요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-163"><img src="./assets/roster/163.jpg" alt="XXD Panel 163 · 작은 실루엣 · 평면 색면 단순화 · 면 더스트백" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-163"><strong>163</strong> · 작은 실루엣 · 평면 색면 단순화 · 면 더스트백</a><br><sub>깔끔한 단색 색면 몇 개로 사진 속 주인공을 추려, 화면 한가운데 작은 도장처럼 담아내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-164"><img src="./assets/roster/164.jpg" alt="XXD Panel 164 · 담묵으로 떠오른 산 · 건축 제도 선화 · 정원 두루마리 그림" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-164"><strong>164</strong> · 담묵으로 떠오른 산 · 건축 제도 선화 · 정원 두루마리 그림</a><br><sub>사진을 옅은 먹빛 산수 속 미니어처 건축 풍경으로 바꾸고, 건축가의 스케치 같은 선을 살려 주황을 한 점만 얹어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-165"><img src="./assets/roster/165.jpg" alt="XXD Panel 165 · 중앙 세로 틈 · 기하 색면 콜라주 · 창문형 종이 상자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-165"><strong>165</strong> · 중앙 세로 틈 · 기하 색면 콜라주 · 창문형 종이 상자</a><br><sub>연한 종이 한가운데를 세로로 거칠게 찢어 틈을 내고, 사진 속 주인공이 기하학적 색면으로 그 틈에서 드러나요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-166"><img src="./assets/roster/166.jpg" alt="XXD Panel 166 · 미색 절삭면 사각 단 · 아이소메트릭 투영 · 건축 모형" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-166"><strong>166</strong> · 미색 절삭면 사각 단 · 아이소메트릭 투영 · 건축 모형</a><br><sub>사진 속 주인공을 아이소메트릭 투영 미니어처 모형으로 만들어 층층이 솟아오르게 하고, 낮은 부조처럼 표현해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-167"><img src="./assets/roster/167.jpg" alt="XXD Panel 167 · 컬러 잉크 물결 · 두꺼운 잉크 부조 · 수제 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-167"><strong>167</strong> · 컬러 잉크 물결 · 두꺼운 잉크 부조 · 수제 카드</a><br><sub>사진 속 주인공을 중앙의 추상적인 물결 위에 놓고, 두꺼운 잉크를 눌러 찍어 만든 부조처럼 표현해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-168"><img src="./assets/roster/168.jpg" alt="XXD Panel 168 · 거친 사각 색면 · 네거티브 스페이스 기법 · 수채화 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-168"><strong>168</strong> · 거친 사각 색면 · 네거티브 스페이스 기법 · 수채화 카드</a><br><sub>흰 종이에 따뜻한 색면을 여러 겹 붓질하고, 일부러 남겨 둔 종이의 흰 부분이 사진의 주인공이 돼요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-169"><img src="./assets/roster/169.jpg" alt="XXD Panel 169 · 목탄선의 작은 풍경 · 옅은 수채 포인트 채색 · 장 끝 삽화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-169"><strong>169</strong> · 목탄선의 작은 풍경 · 옅은 수채 포인트 채색 · 장 끝 삽화</a><br><sub>사진 속 주인공을 느슨한 숯빛 검은 먹선과 옅은 황토색 담채로 작은 단독 삽화처럼 그려요. 중요한 부분을 그린 뒤 멈춰요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-170"><img src="./assets/roster/170.jpg" alt="XXD Panel 170 · 숯빛 녹빛 실루엣 · 오일 파스텔 드라이 터치 · 잡지 컷" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-170"><strong>170</strong> · 숯빛 녹빛 실루엣 · 오일 파스텔 드라이 터치 · 잡지 컷</a><br><sub>숯검정과 약간의 녹슨 붉은색만으로, 거친 크레용 몇 획을 더해 사진의 주인공을 아주 작은 삽화로 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-171"><img src="./assets/roster/171.jpg" alt="XXD Panel 171 · 가는 회색 세로선 · 흩어진 섬 구도 · 다실 족자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-171"><strong>171</strong> · 가는 회색 세로선 · 흩어진 섬 구도 · 다실 족자</a><br><sub>넓은 면적의 따뜻한 흰 바탕에 가늘고 옅은 세로선을 몇 줄 세워, 사진 속 사람과 사물을 작은 섬처럼 드문드문 흩어 놓아요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-172"><img src="./assets/roster/172.jpg" alt="XXD Panel 172 · 담채 큰 원 · 반투명 겹침 · 갤러리 초대장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-172"><strong>172</strong> · 담채 큰 원 · 반투명 겹침 · 갤러리 초대장</a><br><sub>사진 속 주인공을 작게 정중앙에 두고, 뒤에는 옅은 반투명 기하 도형 몇 개를 띄워요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-173"><img src="./assets/roster/173.jpg" alt="XXD Panel 173 · 온백색 종이 풍경 · 여백 중심 구도 · 승강장 공익 광고" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-173"><strong>173</strong> · 온백색 종이 풍경 · 여백 중심 구도 · 승강장 공익 광고</a><br><sub>사진을 오래된 책 페이지와 글자로 이룬 작은 종이 풍경으로 압축해 넓은 온백색 여백 위에 띄워요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-174"><img src="./assets/roster/174.jpg" alt="XXD Panel 174 · 흰 테두리 스티커 · 굵은 오일 파스텔 콜라주 · 여행 앨범" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-174"><strong>174</strong> · 흰 테두리 스티커 · 굵은 오일 파스텔 콜라주 · 여행 앨범</a><br><sub>사진 속 주인공을 굵은 손그림 스티커 조각으로 나눠 화면 한가운데 다시 모아 하나로 만들어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-175"><img src="./assets/roster/175.jpg" alt="XXD Panel 175 · 호박빛 작은 풍경 · 다층 얕은 부조 · 종이 벽장식" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-175"><strong>175</strong> · 호박빛 작은 풍경 · 다층 얕은 부조 · 종이 벽장식</a><br><sub>사진을 따뜻한 호박빛이 종이 층 사이로 비치는, 작고 겹겹이 쌓인 아이보리색 종이 조각으로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-176"><img src="./assets/roster/176.jpg" alt="XXD Panel 176 · 가는 금선 고리 · 공필 선화 · 색칠한 회중시계판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-176"><strong>176</strong> · 가는 금선 고리 · 공필 선화 · 색칠한 회중시계판</a><br><sub>사진 속 주인공을 공필 세선으로 그린 정교한 원형 장식판의 중심에 앉히고, 층층이 띄워 바깥으로 갈수록 성기게 배치해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-177"><img src="./assets/roster/177.jpg" alt="XXD Panel 177 · 청록 꽃가지 원형 풍경 · 다색 판화 · 여행 책갈피" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-177"><strong>177</strong> · 청록 꽃가지 원형 풍경 · 다색 판화 · 여행 책갈피</a><br><sub>사진의 핵심을 작고 불규칙한 판화 섬 하나에 눌러 담아, 먹빛 남색과 회색빛 올리브그린, 주홍빛 한 점으로 새겨요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-178"><img src="./assets/roster/178.jpg" alt="XXD Panel 178 · 이끼빛 작은 표식 · 어설픈 선화 · 손글씨 쪽지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-178"><strong>178</strong> · 이끼빛 작은 표식 · 어설픈 선화 · 손글씨 쪽지</a><br><sub>사진을 오래된 잉크로 툭 그린 작은 표시 하나로 줄여, 오래된 다이어리 귀퉁이에 툭 남긴 한 획처럼 보여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-179"><img src="./assets/roster/179.jpg" alt="XXD Panel 179 · 물결 종이띠 · 미니어처 배치 콜라주 · 시선집 별책" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-179"><strong>179</strong> · 물결 종이띠 · 미니어처 배치 콜라주 · 시선집 별책</a><br><sub>사진의 핵심을 몇 점의 미니어처 전시품으로 만들어, 공중에 뜬 상아색 리본 위에 띄엄띄엄 놓아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-180"><img src="./assets/roster/180.jpg" alt="XXD Panel 180 · 바랜 이중 원 · 목판 다색 인쇄 · 여행 기념 도장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-180"><strong>180</strong> · 바랜 이중 원 · 목판 다색 인쇄 · 여행 기념 도장</a><br><sub>사진의 주인공과 주변 단서 한두 가지를 낡은 아이보리색 종이 위에 둥근 빈티지 기념 도장으로 새겨요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-181"><img src="./assets/roster/181.jpg" alt="XXD Panel 181 · 먹선과 주홍 인장 · 채묵 사의화 · 흰 종이 접부채" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-181"><strong>181</strong> · 먹선과 주홍 인장 · 채묵 사의화 · 흰 종이 접부채</a><br><sub>먹을 뼈대로 삼고 옅은 색을 곁들여, 사진을 여백이 넉넉한 작은 채묵화 소품으로 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-182"><img src="./assets/roster/182.jpg" alt="XXD Panel 182 · 격자 픽셀 아트 · 안티앨리어싱 없음 · 흰 테두리 슬라이드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-182"><strong>182</strong> · 격자 픽셀 아트 · 안티앨리어싱 없음 · 흰 테두리 슬라이드</a><br><sub>사진 속 대상을 작고 각진 사각 픽셀 그림으로 압축해 넓은 여백에 조용히 놓아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-183"><img src="./assets/roster/183.jpg" alt="XXD Panel 183 · 솔잎빛 풍경 · 모서리 구도 · 호텔 키 카드 케이스" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-183"><strong>183</strong> · 솔잎빛 풍경 · 모서리 구도 · 호텔 키 카드 케이스</a><br><sub>사진의 주제를 모서리 한쪽에 모인 작은 자연 형태로 간결하게 표현하고, 크림색 바탕 한쪽을 짙은 초록으로 눌러줘요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-184"><img src="./assets/roster/184.jpg" alt="XXD Panel 184 · 나무 창턱 정물 · 먹선 담채 · 여행 장서표" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-184"><strong>184</strong> · 나무 창턱 정물 · 먹선 담채 · 여행 장서표</a><br><sub>사진 속 일상의 디테일을 작은 정사각형 장면에 담아, 느슨한 선과 색연필 수채화로 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-185"><img src="./assets/roster/185.jpg" alt="XXD Panel 185 · 연한 아이스 블루 한 점 · 네거티브 스페이스 구도 · 산문집" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-185"><strong>185</strong> · 연한 아이스 블루 한 점 · 네거티브 스페이스 구도 · 산문집</a><br><sub>사진 속 주제를 작고 흑백인 손그림 스티커 그래픽으로 그리고, 옅은 색을 한 곳에만 살짝 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-186"><img src="./assets/roster/186.jpg" alt="XXD Panel 186 · 아홉 칸 장면 조각 · 평면 색면 다시 그리기 · 전시 연작" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-186"><strong>186</strong> · 아홉 칸 장면 조각 · 평면 색면 다시 그리기 · 전시 연작</a><br><sub>사진을 기억에 남은 아홉 장면으로 나눠 부드러운 평면 기하 색면으로 3×3 격자에 배열해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-187"><img src="./assets/roster/187.jpg" alt="XXD Panel 187 · 낡은 종이 굵은 글씨 · 사진 조각 콜라주 · 기록 자료 봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-187"><strong>187</strong> · 낡은 종이 굵은 글씨 · 사진 조각 콜라주 · 기록 자료 봉투</a><br><sub>사진 속 주인공을 사진 조각과 제도선으로 엮은 아카이브 콜라주로 만들고, 뒤에는 초대형 글자를 깔아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-188"><img src="./assets/roster/188.jpg" alt="XXD Panel 188 · 옅은 모래금색 큰 글자 · 작은 피사체 구도 · 박물관 티켓" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-188"><strong>188</strong> · 옅은 모래금색 큰 글자 · 작은 피사체 구도 · 박물관 티켓</a><br><sub>사진 속 주인공을 작은 건축 표본처럼 줄여 오래된 종이빛 바탕의 여백에 두고, 옅은 모래금색 제목을 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-189"><img src="./assets/roster/189.jpg" alt="XXD Panel 189 · 좁은 이중선 옆칸 · 별색 오버프린트 · 낡은 철제 상자 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-189"><strong>189</strong> · 좁은 이중선 옆칸 · 별색 오버프린트 · 낡은 철제 상자 라벨</a><br><sub>사진을 오래된 성냥갑 라벨 속 작은 삽화로 그리고, 이중 테두리와 좁은 옆 칸을 더해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-190"><img src="./assets/roster/190.jpg" alt="XXD Panel 190 · 가장자리가 흩어지는 담채 · 드라이 파스텔 터치 · 화실 습작" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-190"><strong>190</strong> · 가장자리가 흩어지는 담채 · 드라이 파스텔 터치 · 화실 습작</a><br><sub>사진을 작고 소박한 파스텔 소품처럼 그려요. 차가운 회색조를 주로 쓰고 따뜻한 색은 살짝만 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-191"><img src="./assets/roster/191.jpg" alt="XXD Panel 191 · 보송한 사각화 · 파스텔 드라이 터치 겹침 · 바닷가 기념품" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-191"><strong>191</strong> · 보송한 사각화 · 파스텔 드라이 터치 겹침 · 바닷가 기념품</a><br><sub>사진을 가장자리가 보송한 작은 직사각형 파스텔 색면에 그려 넓은 여백 속에 띄워요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-192"><img src="./assets/roster/192.jpg" alt="XXD Panel 192 · 크라프트지 실루엣 · 2색 실크스크린 · 포크송 가사집" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-192"><strong>192</strong> · 크라프트지 실루엣 · 2색 실크스크린 · 포크송 가사집</a><br><sub>사진을 작은 실루엣 그래픽 하나로 압축해, 복고풍 색 2~4가지로 종이에 찍어 내요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-193"><img src="./assets/roster/193.jpg" alt="XXD Panel 193 · 회청색 가로띠 풍경 · 수채 드라이 브러시 · 영화제 프로그램" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-193"><strong>193</strong> · 회청색 가로띠 풍경 · 수채 드라이 브러시 · 영화제 프로그램</a><br><sub>사진을 옅은 색의 낮은 받침 위에 놓인 차분한 회색조 수채화 형태 몇 개로 그리고, 둘레에는 종이 여백을 넓게 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-194"><img src="./assets/roster/194.jpg" alt="XXD Panel 194 · 두툼한 사각 블록 · 아이소메트릭 · 미니 오르골" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-194"><strong>194</strong> · 두툼한 사각 블록 · 아이소메트릭 · 미니 오르골</a><br><sub>사진 속 대상을 평면 받침대에서 솟아나는 밝은 아이소메트릭 블록 모형으로 표현해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-195"><img src="./assets/roster/195.jpg" alt="XXD Panel 195 · 풍경을 품은 인물 · 부분 포인트 채색 · 개인 사진집" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-195"><strong>195</strong> · 풍경을 품은 인물 · 부분 포인트 채색 · 개인 사진집</a><br><sub>사진을 흑백과 따뜻한 회색 톤의 아카이브 포토몽타주로 다시 엮고, 원본의 밝은 색 한 점만 남겨요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-196"><img src="./assets/roster/196.jpg" alt="XXD Panel 196 · 옅은 그림자를 드리운 사람 · 조감 시점 · 음반 재킷" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-196"><strong>196</strong> · 옅은 그림자를 드리운 사람 · 조감 시점 · 음반 재킷</a><br><sub>사진 속 사람을 정수리 바로 위에서 내려다본 모습으로, 원과 캡슐 모양으로 이루어진 평면적인 기하학 인물로 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-197"><img src="./assets/roster/197.jpg" alt="XXD Panel 197 · 채색된 둥근 새장 · 민예풍 평면 손그림 · 탁상 스노우볼" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-197"><strong>197</strong> · 채색된 둥근 새장 · 민예풍 평면 손그림 · 탁상 스노우볼</a><br><sub>사진의 주제를 새장 안에 담아, 평면적이고 따뜻한 민예풍 손그림으로 작은 세계를 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-198"><img src="./assets/roster/198.jpg" alt="XXD Panel 198 · 구름 위 소품 · 하프톤 망점 · 동화극 무대막" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-198"><strong>198</strong> · 구름 위 소품 · 하프톤 망점 · 동화극 무대막</a><br><sub>사진 속 피사체를 무중력으로 떠 있는 콘셉트 패션 일러스트로 그리고, 콜라주와 하프톤 망점, 제한된 색상으로 인쇄해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-199"><img src="./assets/roster/199.jpg" alt="XXD Panel 199 · 선명한 색면 · 하프톤 망점 · 아트 마켓 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-199"><strong>199</strong> · 선명한 색면 · 하프톤 망점 · 아트 마켓 포스터</a><br><sub>사진 속 주인공을 작은 크기의 패션 일러스트 몇 개로 줄여, 밝고 넓은 따뜻한 흰 여백에 띄워요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-200"><img src="./assets/roster/200.jpg" alt="XXD Panel 200 · 안개빛 푸른 선화 · 여백 중심 구도 · 손글씨 메모" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-200"><strong>200</strong> · 안개빛 푸른 선화 · 여백 중심 구도 · 손글씨 메모</a><br><sub>안개빛 푸른 회색 한 가지 색의 느슨한 선으로 사진을 작은 스케치 흔적이 남은 선화로 그려요.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>201–250</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-201"><img src="./assets/roster/201.jpg" alt="XXD Panel 201 · 점토 받침 · 수제 미니 디오라마 · 탁상 소품" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-201"><strong>201</strong> · 점토 받침 · 수제 미니 디오라마 · 탁상 소품</a><br><sub>사진 속 주인공을 크림색 계열의 수제 미니어처로 만들어 넓은 여백에 차분히 놓아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-202"><img src="./assets/roster/202.jpg" alt="XXD Panel 202 · 한 획 수채화 · 보조선 구도 · 캠핑 초대장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-202"><strong>202</strong> · 한 획 수채화 · 보조선 구도 · 캠핑 초대장</a><br><sub>사진에서 구조를 드러내는 선을 몇 개 뽑아낸 뒤, 주된 형태를 선에 걸린 청회색 기하학적 선화로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-203"><img src="./assets/roster/203.jpg" alt="XXD Panel 203 · 거친 물감 덩어리 · 팔레트 나이프 임파스토 · 스케치 화판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-203"><strong>203</strong> · 거친 물감 덩어리 · 팔레트 나이프 임파스토 · 스케치 화판</a><br><sub>사진을 팔레트 나이프 임파스토로 그린 작은 유화 풍경으로 바꿔 넓은 여백에 담으면 예술 엽서처럼 보여요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-204"><img src="./assets/roster/204.jpg" alt="XXD Panel 204 · 안개빛 잔상 · 소프트 포커스 확산 · 무광 트레이싱지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-204"><strong>204</strong> · 안개빛 잔상 · 소프트 포커스 확산 · 무광 트레이싱지</a><br><sub>사진 속 주인공을 부드럽게 초점이 흐려진 빛과 흐릿한 실루엣의 작은 조각으로 바꿔, 빛이 남긴 기억처럼 표현해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-205"><img src="./assets/roster/205.jpg" alt="XXD Panel 205 · 구름 모양 사진 · 손그림 선 덧그리기 · 라이프스타일 계간지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-205"><strong>205</strong> · 구름 모양 사진 · 손그림 선 덧그리기 · 라이프스타일 계간지</a><br><sub>사진을 둥글고 유기적인 형태로 오려내고, 가는 손그림 선화를 겹쳐 따뜻한 색조에 테라코타 오렌지를 살짝 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-206"><img src="./assets/roster/206.jpg" alt="XXD Panel 206 · 연파랑 종이 풍경 · 카드지 얕은 부조 · 여행 앨범 표지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-206"><strong>206</strong> · 연파랑 종이 풍경 · 카드지 얕은 부조 · 여행 앨범 표지</a><br><sub>사진 속 주제를 부드러운 종이색과 넓은 여백을 살려, 종이를 여러 겹 쌓은 작은 얕은 부조 풍경으로 표현해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-207"><img src="./assets/roster/207.jpg" alt="XXD Panel 207 · 안개빛 파랑 조각사진 · 혼합 매체 콜라주 · 종이 앨범" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-207"><strong>207</strong> · 안개빛 파랑 조각사진 · 혼합 매체 콜라주 · 종이 앨범</a><br><sub>사진을 중앙의 작은 사진 조각과 선화를 더한 콜라주로 바꿔, 연한 파랑과 흰색 바탕 위에 놓인 잡지 삽지처럼 보여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-208"><img src="./assets/roster/208.jpg" alt="XXD Panel 208 · 작은 파랑 분홍 색면 · 도형과 바탕 재구성 · 전시 초대장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-208"><strong>208</strong> · 작은 파랑 분홍 색면 · 도형과 바탕 재구성 · 전시 초대장</a><br><sub>사진을 파랑과 분홍 색면, 검은 선 무늬로 이뤄진 작은 모더니즘 추상 그래픽으로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-209"><img src="./assets/roster/209.jpg" alt="XXD Panel 209 · 접힌 종이 프레임 · 부분 자르기 · 갤러리 월간 소식지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-209"><strong>209</strong> · 접힌 종이 프레임 · 부분 자르기 · 갤러리 월간 소식지</a><br><sub>사진을 종이 위 작은 이미지로 줄이고 아카이브식 캡션 몇 줄을 곁들이면, 정성껏 간직한 사진집의 한 페이지 같아요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-210"><img src="./assets/roster/210.jpg" alt="XXD Panel 210 · 한쪽의 작은 실경 · 사진 콜라주 · 항공 편지지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-210"><strong>210</strong> · 한쪽의 작은 실경 · 사진 콜라주 · 항공 편지지</a><br><sub>사진 속 주인공을 작은 사진 콜라주로 줄이고, 차가운 파랑의 손그림 선과 작은 기포, 기호를 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-211"><img src="./assets/roster/211.jpg" alt="XXD Panel 211 · 맑은 색면 풍경 · 평면 그래픽 요약 · 여행 안내서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-211"><strong>211</strong> · 맑은 색면 풍경 · 평면 그래픽 요약 · 여행 안내서</a><br><sub>사진을 작은 기하학적 색면 그래픽 하나로 압축하고, 색은 대상의 정체성이나 재질, 계절에 맞춰 골라요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-212"><img src="./assets/roster/212.jpg" alt="XXD Panel 212 · 순백 소형 조형물 · 건축 매스 스터디 · 미술관 패널" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-212"><strong>212</strong> · 순백 소형 조형물 · 건축 매스 스터디 · 미술관 패널</a><br><sub>사진의 주된 형태를 넓은 빈 공간에 떠 있는 작은 흰색 콘셉트 모형으로 표현해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-213"><img src="./assets/roster/213.jpg" alt="XXD Panel 213 · 쪽빛 작은 풍경 · 넓은 여백 · 낡은 찻통 스티커" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-213"><strong>213</strong> · 쪽빛 작은 풍경 · 넓은 여백 · 낡은 찻통 스티커</a><br><sub>사진 속 감정과 관계를 따뜻한 낡은 종이 위에 차가운 단색 선화로 담아 시적인 작은 소품으로 그려내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-214"><img src="./assets/roster/214.jpg" alt="XXD Panel 214 · 컬러 섬 · 드라이 파스텔 채색 · 백자 다과 접시" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-214"><strong>214</strong> · 컬러 섬 · 드라이 파스텔 채색 · 백자 다과 접시</a><br><sub>사진을 넓은 흰 종이 위에 실제 색을 살린 거친 종이 오리기 느낌의 작은 스팟 일러스트로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-215"><img src="./assets/roster/215.jpg" alt="XXD Panel 215 · 떠 있는 회백색 블록 · 아이소메트릭 도해 · 설계 수업 자료" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-215"><strong>215</strong> · 떠 있는 회백색 블록 · 아이소메트릭 도해 · 설계 수업 자료</a><br><sub>사진 속 대상을 흰색과 회색의 정밀하고 작은 아이소메트릭 도해로 바꾸고, 황토색 포인트를 한 곳만 더해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-216"><img src="./assets/roster/216.jpg" alt="XXD Panel 216 · 구석의 단색 인쇄 블록 · 초대형 여백 · 필름 인화 봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-216"><strong>216</strong> · 구석의 단색 인쇄 블록 · 초대형 여백 · 필름 인화 봉투</a><br><sub>사진을 따뜻한 종이의 넓은 면 위에 아주 작은 단색 인쇄 블록 하나로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-217"><img src="./assets/roster/217.jpg" alt="XXD Panel 217 · 흰 테두리 컷아웃 · 혼합 매체 콜라주 · 호스텔 사진 벽" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-217"><strong>217</strong> · 흰 테두리 컷아웃 · 혼합 매체 콜라주 · 호스텔 사진 벽</a><br><sub>사진 속 주된 대상을 오려내 손그림 낙서와 종이 조각을 더해 산뜻한 잡지풍 콜라주로 완성해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-218"><img src="./assets/roster/218.jpg" alt="XXD Panel 218 · 보송한 작은 풍경 · 수제 양모 펠트 · 낮잠 담요" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-218"><strong>218</strong> · 보송한 작은 풍경 · 수제 양모 펠트 · 낮잠 담요</a><br><sub>사진을 작고 간결한 그림책 장면으로 추린 뒤, 부드러운 수제 양모 펠트로 만들어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-219"><img src="./assets/roster/219.jpg" alt="XXD Panel 219 · 선명한 색 스케치 · 색연필 포인트 채색 · 영어 문구 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-219"><strong>219</strong> · 선명한 색 스케치 · 색연필 포인트 채색 · 영어 문구 카드</a><br><sub>사진을 여행 다이어리 한 페이지에 검은색 스케치로 그리고 색연필로 몇 군데만 색을 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-220"><img src="./assets/roster/220.jpg" alt="XXD Panel 220 · 크레용 드로잉 · 부분 포인트 채색 · 캔버스 가방" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-220"><strong>220</strong> · 크레용 드로잉 · 부분 포인트 채색 · 캔버스 가방</a><br><sub>사진을 둥글고 느슨한 선으로 그린 귀여운 손그림 낙서로 바꾸고, 색은 몇 군데만 살짝 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-221"><img src="./assets/roster/221.jpg" alt="XXD Panel 221 · 군데군데 벗겨진 잉크 윤곽 · 목판화 · 문인 시전지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-221"><strong>221</strong> · 군데군데 벗겨진 잉크 윤곽 · 목판화 · 문인 시전지</a><br><sub>사진을 도장 같은 작은 현대 중국풍 별색 판화로 압축해 넓은 동양적 여백에 담아요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-222"><img src="./assets/roster/222.jpg" alt="XXD Panel 222 · 선명한 주황 글자 · 기능별 컬러 분리 · 예술 축제 배지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-222"><strong>222</strong> · 선명한 주황 글자 · 기능별 컬러 분리 · 예술 축제 배지</a><br><sub>사진 속 주인공을 글자와 기하학적 블록으로 쌓아 만든 작고 다채로운 랜드마크로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-223"><img src="./assets/roster/223.jpg" alt="XXD Panel 223 · 흩어진 먹빛 조각 · 목판화 · 박물 도감" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-223"><strong>223</strong> · 흩어진 먹빛 조각 · 목판화 · 박물 도감</a><br><sub>사진을 서로 이어지지 않는 작은 목판화 이미지 여러 점으로 나누어 오래된 도감의 한 페이지처럼 보이게 해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-224"><img src="./assets/roster/224.jpg" alt="XXD Panel 224 · 깨진 도자기로 맞춘 주인공 · 태토와 틈 · 붉은 인장 쪽지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-224"><strong>224</strong> · 깨진 도자기로 맞춘 주인공 · 태토와 틈 · 붉은 인장 쪽지</a><br><sub>중국 도자기 조각으로 사진 속 주인공을 다시 맞추고, 틈과 균열, 넓은 도자기 흰색을 남겨요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-225"><img src="./assets/roster/225.jpg" alt="XXD Panel 225 · 메모지와 클립 · 혼합 매체 콜라주 · 영감 보드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-225"><strong>225</strong> · 메모지와 클립 · 혼합 매체 콜라주 · 영감 보드</a><br><sub>메모지와 클립, 테이프, 종잇조각으로 사진을 한 페이지의 비주얼 다이어리로 다시 꾸며요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-226"><img src="./assets/roster/226.jpg" alt="XXD Panel 226 · 노릇한 쿠키 테두리 · 아이싱 얕은 부조 · 베이커리 선물" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-226"><strong>226</strong> · 노릇한 쿠키 테두리 · 아이싱 얕은 부조 · 베이커리 선물</a><br><sub>사진 속 중심 소재와 배경을 함께 둥글고 작은 무광 아이싱 쿠키 부조로 만들어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-227"><img src="./assets/roster/227.jpg" alt="XXD Panel 227 · 두꺼운 색실 테두리 · 채움 스티치 자수 · 탐사대 패치" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-227"><strong>227</strong> · 두꺼운 색실 테두리 · 채움 스티치 자수 · 탐사대 패치</a><br><sub>사진을 오버로크 테두리와 새틴 스티치 글자, 짧은 번호가 들어간 기계 자수 임무 패치로 옮겨요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-228"><img src="./assets/roster/228.jpg" alt="XXD Panel 228 · 보풀 가장자리 소품 · 종이 오리기 콜라주 · 장터 소판화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-228"><strong>228</strong> · 보풀 가장자리 소품 · 종이 오리기 콜라주 · 장터 소판화</a><br><sub>사진을 독립 서점에서 볼 법한 손수 만든 종이 작품으로 바꿔요. 서툴고 투박한 종이 오리기에 별색 몇 가지를 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-229"><img src="./assets/roster/229.jpg" alt="XXD Panel 229 · 파스텔 정물 · 과슈 드라이 브러시 · 베이킹 페이퍼" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-229"><strong>229</strong> · 파스텔 정물 · 과슈 드라이 브러시 · 베이킹 페이퍼</a><br><sub>사진의 영혼을 작고 둥근 파스텔 신민예풍 삽화로 담아 조용하고 향수를 불러일으키는 느낌을 살려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-230"><img src="./assets/roster/230.jpg" alt="XXD Panel 230 · 촘촘한 단색 가로선 · 도지 반전 · 공익 캠페인 리플릿" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-230"><strong>230</strong> · 촘촘한 단색 가로선 · 도지 반전 · 공익 캠페인 리플릿</a><br><sub>손으로 촘촘히 그린 짧은 선으로 배경을 채워 주인공을 거대한 흰 실루엣으로 남기고, 옆에는 아주 작은 사람 한 명만 서 있습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-231"><img src="./assets/roster/231.jpg" alt="XXD Panel 231 · 비스듬한 영어 문구 · 색연필 평면 채색 · 작은 데스크 매트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-231"><strong>231</strong> · 비스듬한 영어 문구 · 색연필 평면 채색 · 작은 데스크 매트</a><br><sub>사진을 작고 느슨한 컬러 손그림으로 담아요. 흔들리는 색 윤곽선과 마커, 색연필을 쓰고 주변은 넉넉히 비워 둬요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-232"><img src="./assets/roster/232.jpg" alt="XXD Panel 232 · 세이지 그린 언덕 · 실크스크린 오버프린트 · 포켓북 표지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-232"><strong>232</strong> · 세이지 그린 언덕 · 실크스크린 오버프린트 · 포켓북 표지</a><br><sub>사진을 조용히 펼쳐지는 가로 색 띠 풍경으로 압축하고, 사람은 아주 작은 문장 부호처럼 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-233"><img src="./assets/roster/233.jpg" alt="XXD Panel 233 · 색실 소형 부조 · 핸드 터프팅 · 벽걸이 태피스트리" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-233"><strong>233</strong> · 색실 소형 부조 · 핸드 터프팅 · 벽걸이 태피스트리</a><br><sub>사진을 밝은 색의 루프 파일 원사로 만든 작은 벽걸이 몇 점으로 다시 만들어 옅은 단색 바탕에 흩어 놓아요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-234"><img src="./assets/roster/234.jpg" alt="XXD Panel 234 · 산뜻한 색면 · 비대칭 그리드 · 디자인 제안 보드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-234"><strong>234</strong> · 산뜻한 색면 · 비대칭 그리드 · 디자인 제안 보드</a><br><sub>사진을 젊은 느낌의 디지털 에디토리얼 키 비주얼로 정리해요: 단색 면, 둥근 모듈, 가는 선, 넓은 여백.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-235"><img src="./assets/roster/235.jpg" alt="XXD Panel 235 · 민트 레이스 흰 접시 · 픽셀 아트 · 요리 메뉴" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-235"><strong>235</strong> · 민트 레이스 흰 접시 · 픽셀 아트 · 요리 메뉴</a><br><sub>사진을 민트빛 꿈속의 픽셀 요리 배지로 바꿔요. 중심은 또렷하고 가장자리는 흰색으로 부드럽게 스며들어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-236"><img src="./assets/roster/236.jpg" alt="XXD Panel 236 · 흑회색 도형 · 네거티브 스페이스 컷아웃 · 시설 안내 표지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-236"><strong>236</strong> · 흑회색 도형 · 네거티브 스페이스 컷아웃 · 시설 안내 표지</a><br><sub>사진을 아주 작은 흑백 기하학 기호 하나로 압축해 끊김 없는 흰 바탕 한가운데 놓아요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-237"><img src="./assets/roster/237.jpg" alt="XXD Panel 237 · 파랑초록 버블 낙서 · 흰 테두리 다이컷 · Y2K 스티커사진" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-237"><strong>237</strong> · 파랑초록 버블 낙서 · 흰 테두리 다이컷 · Y2K 스티커사진</a><br><sub>같은 대상을 흰 테두리 스티커 몇 장으로 나눠, 연한 회보라색 neo-Y2K 독립 잡지 한 페이지에 흩어 붙여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-238"><img src="./assets/roster/238.jpg" alt="XXD Panel 238 · 숯검정 미니어처 · 나이브 과슈 · 그림책 뒤표지 그림" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-238"><strong>238</strong> · 숯검정 미니어처 · 나이브 과슈 · 그림책 뒤표지 그림</a><br><sub>사진을 작고 여리고 살짝 어두운 과슈 그림책 속 형상으로 담아내고, 주변은 거의 온통 여백으로 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-239"><img src="./assets/roster/239.jpg" alt="XXD Panel 239 · 굵고 둥근 글자 · 리소그래프 오버프린트 · 동아리 전단지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-239"><strong>239</strong> · 굵고 둥근 글자 · 리소그래프 오버프린트 · 동아리 전단지</a><br><sub>사진을 별색 리소그래프 실험 포스터로 바꿔요. 큰 글자를 그림처럼 쓰고, 망점과 어긋난 인쇄, 따뜻한 흰색 종이를 살려요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-240"><img src="./assets/roster/240.jpg" alt="XXD Panel 240 · 귀퉁이 크레용 낙서 · 의도적 멈춤 · 거친 종이 일기장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-240"><strong>240</strong> · 귀퉁이 크레용 낙서 · 의도적 멈춤 · 거친 종이 일기장</a><br><sub>사진을 미완성 크레용 그림으로 엮어 한 페이지의 시각 일기로 담아요. 작은 소재, 따뜻한 흙빛, 넉넉한 여백.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-241"><img src="./assets/roster/241.jpg" alt="XXD Panel 241 · 흑백 잔상 · 손그림 가는 선으로 빈틈 메우기 · 복원 기록장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-241"><strong>241</strong> · 흑백 잔상 · 손그림 가는 선으로 빈틈 메우기 · 복원 기록장</a><br><sub>주요 대상을 시적인 표본 페이지로 만들어요. 일부는 정밀한 흑백 사진으로, 빠진 부분은 여백 속에 연약한 손그림 윤곽으로 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-242"><img src="./assets/roster/242.jpg" alt="XXD Panel 242 · 짙은 초록 위 밝은 색면 · 오일 파스텔 덧칠 · 문 앞 칠판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-242"><strong>242</strong> · 짙은 초록 위 밝은 색면 · 오일 파스텔 덧칠 · 문 앞 칠판</a><br><sub>사진 속 평범한 사물을 짙은 무광 바탕 한가운데에 사탕색 실루엣의 어린아이 그림처럼 서툰 부적으로 그려요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-243"><img src="./assets/roster/243.jpg" alt="XXD Panel 243 · 파란 볼펜 · 크로스 해칭 · 줄 노트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-243"><strong>243</strong> · 파란 볼펜 · 크로스 해칭 · 줄 노트</a><br><sub>사진을 파란 볼펜으로 줄 노트 한 페이지에 옮겨 그리고, 크로스 해칭의 성긴 곳과 촘촘한 곳, 그리는 과정까지 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-244"><img src="./assets/roster/244.jpg" alt="XXD Panel 244 · 흩어지는 가는 먹선 · 수채 번짐 · 손글씨 편지지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-244"><strong>244</strong> · 흩어지는 가는 먹선 · 수채 번짐 · 손글씨 편지지</a><br><sub>사진을 개인 노트에 무심코 그은 한 획처럼 담아요. 작은 대상, 끊긴 먹선, 옅게 번진 수채화 몇 군데.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-245"><img src="./assets/roster/245.jpg" alt="XXD Panel 245 · 무광 파스텔 색면 · 과슈 드라이 브러시 · 동화책 삽화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-245"><strong>245</strong> · 무광 파스텔 색면 · 과슈 드라이 브러시 · 동화책 삽화</a><br><sub>사진을 조용한 기억의 한 페이지로 담아내요. 둥글고 단순하게 그린 작은 형태 둘레에 넓은 흰 종이가 놓여 있어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-246"><img src="./assets/roster/246.jpg" alt="XXD Panel 246 · 큰 색 원 · 구성주의 콜라주 · 전시 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-246"><strong>246</strong> · 큰 색 원 · 구성주의 콜라주 · 전시 포스터</a><br><sub>사진 속 한 대상을 기하학적 색면과 구조선, 넓은 여백으로 이루어진 콘셉트 포스터로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-247"><img src="./assets/roster/247.jpg" alt="XXD Panel 247 · 벨벳 종이 담채화 · 치우친 비네트 구도 · 그림책 면지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-247"><strong>247</strong> · 벨벳 종이 담채화 · 치우친 비네트 구도 · 그림책 면지</a><br><sub>사진 속 한 가지 형상을 색연필과 수채화로 그린 작은 그림책 비네트로 담아내고, 주변은 넓은 여백으로 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-248"><img src="./assets/roster/248.jpg" alt="XXD Panel 248 · 번진 수채화 · 옅은 먹선 · 바다 건너 온 편지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-248"><strong>248</strong> · 번진 수채화 · 옅은 먹선 · 바다 건너 온 편지</a><br><sub>사진 속 모든 것을 그리는 대신, 보고 난 뒤 남은 인상을 그려요. 옅은 먹선과 옅은 수채화로 담아낸 오래된 여행 수첩 한 페이지예요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-249"><img src="./assets/roster/249.jpg" alt="XXD Panel 249 · 안개빛 파스텔 풍경 · 픽셀 디더링 · 레트로 화면 보호기" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-249"><strong>249</strong> · 안개빛 파스텔 풍경 · 픽셀 디더링 · 레트로 화면 보호기</a><br><sub>사진 속 한순간을 레트로 게임 세계의 고요한 한 화면으로 압축해요. 낮은 해상도와 부드러운 색면, 넉넉한 여백이 어우러져요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-250"><img src="./assets/roster/250.jpg" alt="XXD Panel 250 · 하늘빛과 햇살 · 기하 평면 채색 · 분양 책자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-250"><strong>250</strong> · 하늘빛과 햇살 · 기하 평면 채색 · 분양 책자</a><br><sub>사진 속 장면을 추상적인 건축 실루엣과 기하학적 색면, 차분한 여백으로 정리해요.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>251–300</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-251"><img src="./assets/roster/251.jpg" alt="XXD Panel 251 · 흰 틈 컬러 격자 · 디지털 모자이크 · 생물 기록철" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-251"><strong>251</strong> · 흰 틈 컬러 격자 · 디지털 모자이크 · 생물 기록철</a><br><sub>사진 속 대상을 격자 위 픽셀 생명 기호로 압축해, 미래에 보존된 자연 표본처럼 보여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-252"><img src="./assets/roster/252.jpg" alt="XXD Panel 252 · 발그레한 웃는 얼굴 · 의인화 손그림 · 필통 뚜껑 안쪽" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-252"><strong>252</strong> · 발그레한 웃는 얼굴 · 의인화 손그림 · 필통 뚜껑 안쪽</a><br><sub>사진 속 대상을 둥글고 부드러운 다이어리 스티커 하나로 담고, 둘레는 고요한 여백으로 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-253"><img src="./assets/roster/253.jpg" alt="XXD Panel 253 · 부드러운 큰 색 원 · 기하학 플랫 · 브랜드 이념 벽" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-253"><strong>253</strong> · 부드러운 큰 색 원 · 기하학 플랫 · 브랜드 이념 벽</a><br><sub>사진의 주제를 깨끗한 색면 하나의 플랫 심벌로 압축해, 이야기를 여는 시각적 열쇠처럼 보여 줘요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-254"><img src="./assets/roster/254.jpg" alt="XXD Panel 254 · 청회색 사각형 · 기하학적 해체 · 건축 분석도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-254"><strong>254</strong> · 청회색 사각형 · 기하학적 해체 · 건축 분석도</a><br><sub>사진 속 피사체를 반투명한 기하학적 조각으로 나눠 넓은 여백에 띄워요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-255"><img src="./assets/roster/255.jpg" alt="XXD Panel 255 · 톱니 모양 흰 테두리 · 색연필 손그림 · 여행 우표" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-255"><strong>255</strong> · 톱니 모양 흰 테두리 · 색연필 손그림 · 여행 우표</a><br><sub>사진 속 한순간을 작은 여행 기념 우표에 담고, 둘레에는 넓은 빈 종이 여백을 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-256"><img src="./assets/roster/256.jpg" alt="XXD Panel 256 · 소박한 정물 하나 · 손으로 붙인 금박 · 민예전 초대장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-256"><strong>256</strong> · 소박한 정물 하나 · 손으로 붙인 금박 · 민예전 초대장</a><br><sub>사진을 중앙에 놓인 투박하고 소박한 민예풍 작은 그림으로 담아내요. 주요 소재 하나, 감정 하나, 금박 조금.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-257"><img src="./assets/roster/257.jpg" alt="XXD Panel 257 · 끊긴 가는 윤곽선 · 극단적 여백 · 다다미방 종이 병풍" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-257"><strong>257</strong> · 끊긴 가는 윤곽선 · 극단적 여백 · 다다미방 종이 병풍</a><br><sub>사진의 주인공을 아주 가늘고 조금 불규칙한 한 줄로 줄여 넓은 여백에 띄워요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-258"><img src="./assets/roster/258.jpg" alt="XXD Panel 258 · 반쯤 녹은 크림 · 네거티브 스페이스 구도 · 비누 선물 상자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-258"><strong>258</strong> · 반쯤 녹은 크림 · 네거티브 스페이스 구도 · 비누 선물 상자</a><br><sub>사진 속 대상을 아주 작고 부드러운 크림 조형물로 다시 빚어, 크림색의 탁 트인 공간에 띄워요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-259"><img src="./assets/roster/259.jpg" alt="XXD Panel 259 · 미색 섬유지 · 형태를 찾아가는 겹선 · 나만의 필사 노트" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-259"><strong>259</strong> · 미색 섬유지 · 형태를 찾아가는 겹선 · 나만의 필사 노트</a><br><sub>사진 속 대상을 고전 시 원고 한 페이지에 완벽하지 않은 먹선으로 그려요. 예술가가 여러 해 뒤 기억을 더듬어 그린 순간처럼 보여요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-260"><img src="./assets/roster/260.jpg" alt="XXD Panel 260 · 가는 선과 둥근 인장 · 기하학 재구성 · 선향 상자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-260"><strong>260</strong> · 가는 선과 둥근 인장 · 기하학 재구성 · 선향 상자</a><br><sub>사진을 기하학적 기호로 엮은 기억의 지도로 바꿔요. 주인공은 작게 두고 주변은 넓게 비워 둬요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-261"><img src="./assets/roster/261.jpg" alt="XXD Panel 261 · 반폭 색연필 풍경 · 네거티브 스페이스 구도 · 민박집 방명록" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-261"><strong>261</strong> · 반폭 색연필 풍경 · 네거티브 스페이스 구도 · 민박집 방명록</a><br><sub>그곳은 그리지 않고 그곳이 남긴 느낌만 그려요: 색연필과 크레용으로 그린 작은 기억이에요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-262"><img src="./assets/roster/262.jpg" alt="XXD Panel 262 · 톱니 구멍 한 컷 · 필름 프레이밍 · 시사실 샘플 필름" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-262"><strong>262</strong> · 톱니 구멍 한 컷 · 필름 프레이밍 · 시사실 샘플 필름</a><br><sub>사진 속 주인공을 저채도의 오래된 영화 잔상처럼 한 프레임에 담아, 넓은 여백에 조용히 띄워요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-263"><img src="./assets/roster/263.jpg" alt="XXD Panel 263 · 톱니 우표 · 판화 선각 · 기념 초일 봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-263"><strong>263</strong> · 톱니 우표 · 판화 선각 · 기념 초일 봉투</a><br><sub>사진 속 주인공을 작은 기념 우표로 압축해, 간직해 둔 문화 기념품처럼 보여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-264"><img src="./assets/roster/264.jpg" alt="XXD Panel 264 · 비스듬히 문지른 크레용 · 러프 스케치 · 개인 낙서장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-264"><strong>264</strong> · 비스듬히 문지른 크레용 · 러프 스케치 · 개인 낙서장</a><br><sub>덜 그렸지만 감정은 가득한, 개인 스케치북 한 페이지의 서툴고 순수한 선화로 사진을 옮깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-265"><img src="./assets/roster/265.jpg" alt="XXD Panel 265 · 가는 가지 화환 · 수채화 손그림 · 꽃가게 봉인 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-265"><strong>265</strong> · 가는 가지 화환 · 수채화 손그림 · 꽃가게 봉인 라벨</a><br><sub>사진 속 주인공을 꽃과 잎이 감싸는 작은 식물 문장으로 담아, 간직해 온 사적인 인장처럼 보여요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-266"><img src="./assets/roster/266.jpg" alt="XXD Panel 266 · 얼룩진 실루엣 · 기호적 단순화 · 코튼지 태그" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-266"><strong>266</strong> · 얼룩진 실루엣 · 기호적 단순화 · 코튼지 태그</a><br><sub>사진 속 대상을 작은 미니멀 심벌 하나로 간결하게 표현해요. 문화 기관이나 브랜드의 표식처럼요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-267"><img src="./assets/roster/267.jpg" alt="XXD Panel 267 · 가장자리 풀린 천 조각 · 손바느질 홈질 · 원단 견본 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-267"><strong>267</strong> · 가장자리 풀린 천 조각 · 손바느질 홈질 · 원단 견본 카드</a><br><sub>사진 속 주인공을 작은 천 배지로 만들어요: 데님, 바느질, 패치워크, 올 풀린 가장자리.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-268"><img src="./assets/roster/268.jpg" alt="XXD Panel 268 · 아주 작은 표식 · 기호적 단순화 · 소장용 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-268"><strong>268</strong> · 아주 작은 표식 · 기호적 단순화 · 소장용 라벨</a><br><sub>사진 속 주인공을 아주 작고 조용한 시각 기호 하나로 압축해 개인 소장품에 붙이는 표식처럼 만들어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-269"><img src="./assets/roster/269.jpg" alt="XXD Panel 269 · 점선 원과 사물 · 하프톤 망점 · 실험 기록지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-269"><strong>269</strong> · 점선 원과 사물 · 하프톤 망점 · 실험 기록지</a><br><sub>사진 속 대상을 실험 매뉴얼의 작은 개념 기호로 바꿔요: 먹선, 하프톤 망점, 약간의 색면.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-270"><img src="./assets/roster/270.jpg" alt="XXD Panel 270 · 단색 원형 휘장 · 목판화 · 금석인보" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-270"><strong>270</strong> · 단색 원형 휘장 · 목판화 · 금석인보</a><br><sub>사진 속 주인공을 동양 인장 같은 작은 토템으로 응축해, 작고 엄숙한 모습으로 담아요. 사방에는 넓은 여백을 둬요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-271"><img src="./assets/roster/271.jpg" alt="XXD Panel 271 · 흰 바탕 비치는 별색 엠블럼 · 실크스크린 · 리넨 직조 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-271"><strong>271</strong> · 흰 바탕 비치는 별색 엠블럼 · 실크스크린 · 리넨 직조 라벨</a><br><sub>사진 속 주인공을 윤곽 하나로 단순화해, 몇 가지 별색과 종이 위 잉크로 민예풍 개인 엠블럼을 만들어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-272"><img src="./assets/roster/272.jpg" alt="XXD Panel 272 · 검은 먹 캐릭터 · 손그림 선화 · 작가의 친필 드로잉" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-272"><strong>272</strong> · 검은 먹 캐릭터 · 손그림 선화 · 작가의 친필 드로잉</a><br><sub>사진 속 대상을 살짝 표정과 성격이 느껴지는 작은 흑백 손그림 캐릭터 하나로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-273"><img src="./assets/roster/273.jpg" alt="XXD Panel 273 · 금빛 가지와 원형 틀 · 아르누보 선화 · 장원 문장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-273"><strong>273</strong> · 금빛 가지와 원형 틀 · 아르누보 선화 · 장원 문장</a><br><sub>사진 속 주인공을 가느다란 아르누보 선으로 된 예술 문장 하나로 압축하고, 색은 한 가지만 포인트로 써요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-274"><img src="./assets/roster/274.jpg" alt="XXD Panel 274 · 캔디빛 가루선 · 검은 종이 크레용 선화 · 스크래치 종이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-274"><strong>274</strong> · 캔디빛 가루선 · 검은 종이 크레용 선화 · 스크래치 종이</a><br><sub>검은 종이 위에 빛나는 듯한 색색의 크레용 선으로 사진 속 대상을 작은 표식 하나로 그려요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-275"><img src="./assets/roster/275.jpg" alt="XXD Panel 275 · 테두리 없는 풍경 · 드라이 브러시 채색 · 커피 원두 봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-275"><strong>275</strong> · 테두리 없는 풍경 · 드라이 브러시 채색 · 커피 원두 봉투</a><br><sub>사진 속 대상을 둥글고 조금 서툰 손맛이 느껴지는, 오래된 그림책에 찍힌 듯한 작은 수제 배지로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-276"><img src="./assets/roster/276.jpg" alt="XXD Panel 276 · 납빛 보조선 · 복합 투영법 · 기록 보관용 측량 도면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-276"><strong>276</strong> · 납빛 보조선 · 복합 투영법 · 기록 보관용 측량 도면</a><br><sub>사진 속 구조를 해체한 뒤 가느다란 선으로 겹쳐, 미완성 공간 연구처럼 보여 줘요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-277"><img src="./assets/roster/277.jpg" alt="XXD Panel 277 · 공중에 뜬 작은 색면 · 기하학적 단순화 · 브랜드 로고 시안" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-277"><strong>277</strong> · 공중에 뜬 작은 색면 · 기하학적 단순화 · 브랜드 로고 시안</a><br><sub>사진 속 주인공을 기하학적 실루엣과 납작한 색면으로 조합한 작은 모더니즘 기호로 압축해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-278"><img src="./assets/roster/278.jpg" alt="XXD Panel 278 · 제한색 색면 · 실크스크린 오버프린트 · 선물 상자 앞면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-278"><strong>278</strong> · 제한색 색면 · 실크스크린 오버프린트 · 선물 상자 앞면</a><br><sub>사진 속 주인공을 기하학적 색면으로 이루어진 작은 종이 도장으로 오리고, 실크스크린 느낌을 더해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-279"><img src="./assets/roster/279.jpg" alt="XXD Panel 279 · 원호와 색면 · 기하학적 해체 · 인쇄 교정지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-279"><strong>279</strong> · 원호와 색면 · 기하학적 해체 · 인쇄 교정지</a><br><sub>사진 속 주인공을 기하학적 모듈과 가는 선, 작은 번호로 이루어진 포스트디지털 추상 심벌로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-280"><img src="./assets/roster/280.jpg" alt="XXD Panel 280 · 작은 픽셀 배지 · 스위스 그리드 · 측정 기록지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-280"><strong>280</strong> · 작은 픽셀 배지 · 스위스 그리드 · 측정 기록지</a><br><sub>사진의 주인공을 기록 페이지 위에 신호색 하나만 살짝 밝힌 저해상도 픽셀 배지로 담아요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-281"><img src="./assets/roster/281.jpg" alt="XXD Panel 281 · 납작한 작은 소품 · 미니멀 의인화 · 순면 티셔츠" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-281"><strong>281</strong> · 납작한 작은 소품 · 미니멀 의인화 · 순면 티셔츠</a><br><sub>사진 속 주인공을 납작하고 짙은 색의 작은 상형 기호 하나로 줄여요. 무표정하지만 어딘가 생기가 느껴져요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-282"><img src="./assets/roster/282.jpg" alt="XXD Panel 282 · 옅은 색안개 · 반투명 겹침 · 현미경 슬라이드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-282"><strong>282</strong> · 옅은 색안개 · 반투명 겹침 · 현미경 슬라이드</a><br><sub>사진 속 주인공을 부드럽게 다듬어 반투명 겹침과 우윳빛 파스텔로 된 작은 추상 기호 하나로 만들어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-283"><img src="./assets/roster/283.jpg" alt="XXD Panel 283 · 넓은 원 테두리 · 제한색 오버프린트 · 우주 임무 패치" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-283"><strong>283</strong> · 넓은 원 테두리 · 제한색 오버프린트 · 우주 임무 패치</a><br><sub>사진 속 주인공을 우주 시대의 한 기관이 공식 발행한 듯한 배지 하나로 표현해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-284"><img src="./assets/roster/284.jpg" alt="XXD Panel 284 · 해와 달 원형 배지 · 하프톤 인쇄 · 연구기지 철제 명판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-284"><strong>284</strong> · 해와 달 원형 배지 · 하프톤 인쇄 · 연구기지 철제 명판</a><br><sub>사진 속 주인공을 기하학적 틀 안에 넣어, 차가운 색과 따뜻한 색이 맞부딪치는 미니어처 기념비처럼 인쇄해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-285"><img src="./assets/roster/285.jpg" alt="XXD Panel 285 · 짙은 파랑 원형 · 하드 에지 별색 오버프린트 · 탐험대 휘장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-285"><strong>285</strong> · 짙은 파랑 원형 · 하드 에지 별색 오버프린트 · 탐험대 휘장</a><br><sub>사진 속 주인공을 굵은 윤곽과 망점 잉크를 입힌 우표형 과학 기념 배지 하나로 찍어 내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-286"><img src="./assets/roster/286.jpg" alt="XXD Panel 286 · 별과 달 리본 고리 · 리소그래프 인쇄 · 꿈의 오라클 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-286"><strong>286</strong> · 별과 달 리본 고리 · 리소그래프 인쇄 · 꿈의 오라클 카드</a><br><sub>사진에서 가장 간직할 만한 이미지를 하나 골라, 가볍고 조금 낯선 파스텔 토템으로 담아내요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-287"><img src="./assets/roster/287.jpg" alt="XXD Panel 287 · 거친 종이 미니어처 · 불투명 과슈 · 손수 만든 행택" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-287"><strong>287</strong> · 거친 종이 미니어처 · 불투명 과슈 · 손수 만든 행택</a><br><sub>사진 속 주인공을 넓은 빈 종이 위에 손으로 그린 듯한 아주 작은 생명체 하나로 담아내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-288"><img src="./assets/roster/288.jpg" alt="XXD Panel 288 · 별 모양 광채 고리 · 동판화풍 새김선 · 자연사 도판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-288"><strong>288</strong> · 별 모양 광채 고리 · 동판화풍 새김선 · 자연사 도판</a><br><sub>사진 속 주인공을 고대 학자가 기록한 듯한 양피지색 바탕에 가는 선으로 새긴 작은 연구 엠블럼 하나로 담아내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-289"><img src="./assets/roster/289.jpg" alt="XXD Panel 289 · 민예 토템 · 과슈 드라이 브러시 · 잡화 미니 택" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-289"><strong>289</strong> · 민예 토템 · 과슈 드라이 브러시 · 잡화 미니 택</a><br><sub>사진 속 주인공을 특징을 키운 손인쇄 느낌의 소박한 민예 기호 하나로 줄여요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-290"><img src="./assets/roster/290.jpg" alt="XXD Panel 290 · 마 섬유지 소품 · 수제 판화 오버프린트 · 잡화 봉인 스티커" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-290"><strong>290</strong> · 마 섬유지 소품 · 수제 판화 오버프린트 · 잡화 봉인 스티커</a><br><sub>사진 속 주인공을 오래된 그림책에 나올 법한 작은 민속 기호 하나로 압축해요. 윤곽은 떨리고 색은 바랜 듯 표현해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-291"><img src="./assets/roster/291.jpg" alt="XXD Panel 291 · 보송한 크레용 그림 · 크레용 드라이 터치 · 어린이 그림장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-291"><strong>291</strong> · 보송한 크레용 그림 · 크레용 드라이 터치 · 어린이 그림장</a><br><sub>사진 속 주인공을 둥글고 부드러운, 동화 속 캐릭터 표식 같은 작은 토템으로 담아내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-292"><img src="./assets/roster/292.jpg" alt="XXD Panel 292 · 떠 있는 소품 · 크레용 드라이 터치 · 두꺼운 종이 컵받침" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-292"><strong>292</strong> · 떠 있는 소품 · 크레용 드라이 터치 · 두꺼운 종이 컵받침</a><br><sub>사진 속 주인공을 기억을 더듬어 휙 그린 듯한 작은 감정 아이콘 하나로 담아, 개인 다이어리의 표시처럼 보여요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-293"><img src="./assets/roster/293.jpg" alt="XXD Panel 293 · 동글한 일상 소품 · 크레용 드라이 터치 · 작은 법랑 쟁반" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-293"><strong>293</strong> · 동글한 일상 소품 · 크레용 드라이 터치 · 작은 법랑 쟁반</a><br><sub>사진 속 주인공을 낡은 종이 위에 작은 표정이 담긴, 조금 서툴고 시적인 도장 하나로 눌러 담아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-294"><img src="./assets/roster/294.jpg" alt="XXD Panel 294 · 작은 검은 선 뭉치 · 굵은 펜 겹선 · 빈 스케치 종이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-294"><strong>294</strong> · 작은 검은 선 뭉치 · 굵은 펜 겹선 · 빈 스케치 종이</a><br><sub>사진에서 아주 작은 흑백의 사적인 상징 하나만 남기고, 화면 대부분은 여백으로 비워 둬요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-295"><img src="./assets/roster/295.jpg" alt="XXD Panel 295 · 둥글뭉툭한 기호 · 크레용 드라이 터치 · 잼 병 종이 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-295"><strong>295</strong> · 둥글뭉툭한 기호 · 크레용 드라이 터치 · 잼 병 종이 라벨</a><br><sub>사진 속 주인공을 둥글고 살짝 균형이 어긋난, 따뜻하고 조금 서툰 작은 개인 표식 하나로 줄여요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-296"><img src="./assets/roster/296.jpg" alt="XXD Panel 296 · 끊긴 먹선 · 갈필 비백 · 개인 인장 밑그림" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-296"><strong>296</strong> · 끊긴 먹선 · 갈필 비백 · 개인 인장 밑그림</a><br><sub>사진 속 주인공을 속도와 방향이 느껴지는 목탄이나 먹의 한 획으로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-297"><img src="./assets/roster/297.jpg" alt="XXD Panel 297 · 끊긴 목탄선 · 게슈탈트 폐쇄성 · 제품 동봉 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-297"><strong>297</strong> · 끊긴 목탄선 · 게슈탈트 폐쇄성 · 제품 동봉 카드</a><br><sub>사진 속 대상을 윤곽이 끊긴 시각적 암호로 줄여, 보는 사람이 스스로 채워 완성하게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-298"><img src="./assets/roster/298.jpg" alt="XXD Panel 298 · 비백 목탄 자국 · 기호적 단순화 · 갤러리 작품 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-298"><strong>298</strong> · 비백 목탄 자국 · 기호적 단순화 · 갤러리 작품 라벨</a><br><sub>사진 속 주인공을 목탄과 흑연, 먹으로 남긴 작고 반추상적인 흔적 하나로 압축해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-299"><img src="./assets/roster/299.jpg" alt="XXD Panel 299 · 깨진 가장자리의 먹그림자 · 흑백 이진화 · 낡은 복사본" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-299"><strong>299</strong> · 깨진 가장자리의 먹그림자 · 흑백 이진화 · 낡은 복사본</a><br><sub>사진 속 주인공을 알아볼 수는 있지만 완전히 복원할 수는 없는, 여러 번 복사한 듯한 흑백 기록의 잔재로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-300"><img src="./assets/roster/300.jpg" alt="XXD Panel 300 · 흩어지는 검은 점 · 오차 확산 디더링 · 오래된 기록 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-300"><strong>300</strong> · 흩어지는 검은 점 · 오차 확산 디더링 · 오래된 기록 카드</a><br><sub>순수한 검정과 순수한 흰색만 써서 사진 속 주인공을 빈 여백에서 파내고, 가장자리가 흩어지는 작은 도장으로 만들어요.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>301–350</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-301"><img src="./assets/roster/301.jpg" alt="XXD Panel 301 · 흑백 점무늬 아이콘 · 거친 디더링 · 낡은 플로피 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-301"><strong>301</strong> · 흑백 점무늬 아이콘 · 거친 디더링 · 낡은 플로피 라벨</a><br><sub>사진에서 가장 강한 특징을 추려 오래된 컴퓨터에 남아 있을 법한 익명의 흑백 디지털 문양 하나로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-302"><img src="./assets/roster/302.jpg" alt="XXD Panel 302 · 거친 크레용 표식 · 민예풍 기호 단순화 · 잡화점 스티커" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-302"><strong>302</strong> · 거친 크레용 표식 · 민예풍 기호 단순화 · 잡화점 스티커</a><br><sub>원본 사진은 살리고, 주인공을 따뜻하고 조금 익살스러운 네오 나이브풍 수제 배지 하나로 단순화해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-303"><img src="./assets/roster/303.jpg" alt="XXD Panel 303 · 평면 기하 색면 · 네거티브 스페이스 컷아웃 · 브랜드 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-303"><strong>303</strong> · 평면 기하 색면 · 네거티브 스페이스 컷아웃 · 브랜드 카드</a><br><sub>원본 사진은 그대로 두고, 주인공을 사진과 분리돼도 독립적으로 성립하는 기하학적 표식 하나로 추상화해요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-304"><img src="./assets/roster/304.jpg" alt="XXD Panel 304 · 색면을 감싼 곡선 · 미니멀 구성 · 미술관 엠블럼" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-304"><strong>304</strong> · 색면을 감싼 곡선 · 미니멀 구성 · 미술관 엠블럼</a><br><sub>원본 사진은 그대로 살리고, 주인공의 분위기를 유기적인 형태와 기하학적인 형태가 팽팽하게 맞서는 추상 토템 하나로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-305"><img src="./assets/roster/305.jpg" alt="XXD Panel 305 · 흰 틈 굵은 윤곽 · 실크스크린 오버프린트 · 면마 문발" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-305"><strong>305</strong> · 흰 틈 굵은 윤곽 · 실크스크린 오버프린트 · 면마 문발</a><br><sub>원본 사진은 그대로 두고, 주인공을 작게 줄여도 알아볼 수 있는 종이 오리기 실크스크린 민예풍 기호 하나로 만들어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-306"><img src="./assets/roster/306.jpg" alt="XXD Panel 306 · 흰 선과 색면 · 실크스크린 오버프린트 · 작업용 앞치마" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-306"><strong>306</strong> · 흰 선과 색면 · 실크스크린 오버프린트 · 작업용 앞치마</a><br><sub>원본 사진은 그대로 두고, 넓게 비워 둔 종이 위에 아주 작은 민예 실루엣 하나만 남겨요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-307"><img src="./assets/roster/307.jpg" alt="XXD Panel 307 · 색면 도장 · 크레용 드라이 터치 · 물건 손질 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-307"><strong>307</strong> · 색면 도장 · 크레용 드라이 터치 · 물건 손질 카드</a><br><sub>원본 사진은 그대로 두고, 기억에 남는 순간을 따뜻한 생활 속 작은 기호로 담아내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-308"><img src="./assets/roster/308.jpg" alt="XXD Panel 308 · 서툰 색면화 · 실크스크린 오버프린트 · 민예풍 창문 장식" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-308"><strong>308</strong> · 서툰 색면화 · 실크스크린 오버프린트 · 민예풍 창문 장식</a><br><sub>원본 사진은 살리고, 주인공을 어딘가에서 가져온 듯한 종이 문화 배지 하나로 오려내요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-309"><img src="./assets/roster/309.jpg" alt="XXD Panel 309 · 한 획 더한 심볼 · 비주얼 펀 · 도자기 밑면 낙관" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-309"><strong>309</strong> · 한 획 더한 심볼 · 비주얼 펀 · 도자기 밑면 낙관</a><br><sub>원본 사진은 그대로 두고, 피사체를 딱 한 곳만 바꿔 한 번 더 봐야 새 뜻이 보이는 작은 심볼로 압축합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-310"><img src="./assets/roster/310.jpg" alt="XXD Panel 310 · 큰 색면 속 작은 풍경 · 네거티브 스페이스 · 극장 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-310"><strong>310</strong> · 큰 색면 속 작은 풍경 · 네거티브 스페이스 · 극장 포스터</a><br><sub>원본 사진은 그대로 두고, 커다란 자연스러운 형태로 아주 작은 밝은 초점을 감싸 사진 뒤에 숨은 감정을 그려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-311"><img src="./assets/roster/311.jpg" alt="XXD Panel 311 · 거친 섬유질 종이 · 기호적 단순화 · 여행 표본 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-311"><strong>311</strong> · 거친 섬유질 종이 · 기호적 단순화 · 여행 표본 라벨</a><br><sub>원본 사진은 그대로 두고, 주인공을 오래된 책이나 손으로 만든 도장 속 작은 상형 기호 하나로 줄여요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-312"><img src="./assets/roster/312.jpg" alt="XXD Panel 312 · 거친 입자 색면 · 크레용 드라이 터치 · 일기장 삽화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-312"><strong>312</strong> · 거친 입자 색면 · 크레용 드라이 터치 · 일기장 삽화</a><br><sub>원본 사진은 그대로 두고, 주인공을 오래된 어린이 그림책 속에 조용히 떠 있는 기억 도장 하나로 담아내요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-313"><img src="./assets/roster/313.jpg" alt="XXD Panel 313 · 작은 컬러 엠블럼 · 서툰 손그림 · 여행 기념 종이 컵받침" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-313"><strong>313</strong> · 작은 컬러 엠블럼 · 서툰 손그림 · 여행 기념 종이 컵받침</a><br><sub>원본 사진은 그대로 두고, 주인공을 수첩에 여러 번 그려 본 듯한 나만의 기호로 담아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-314"><img src="./assets/roster/314.jpg" alt="XXD Panel 314 · 보슬보슬한 색면 · 오일 파스텔 평면 채색 · 비누 포장지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-314"><strong>314</strong> · 보슬보슬한 색면 · 오일 파스텔 평면 채색 · 비누 포장지</a><br><sub>원본 사진은 그대로 두고, 주인공을 오래된 그림책에 남은 작은 기억의 표식 하나로 간추려요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-315"><img src="./assets/roster/315.jpg" alt="XXD Panel 315 · 흰 점 색면 · 수작업 실크스크린 · 펄프 컵 슬리브" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-315"><strong>315</strong> · 흰 점 색면 · 수작업 실크스크린 · 펄프 컵 슬리브</a><br><sub>원본 사진은 살리고, 윤곽이나 자세, 일부를 종이 오리기와 실크스크린으로 민예풍 문화 표식으로 다듬어요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-316"><img src="./assets/roster/316.jpg" alt="XXD Panel 316 · 펠트 입체 소품 · 기호적 단순화 · 여행 냉장고 자석" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-316"><strong>316</strong> · 펠트 입체 소품 · 기호적 단순화 · 여행 냉장고 자석</a><br><sub>원본 사진은 그대로 두고, 주인공을 펠트나 오븐 점토로 손수 빚은 듯한 작은 소장용 조각으로 바꿔요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-317"><img src="./assets/roster/317.jpg" alt="XXD Panel 317 · 거친 테두리 엠블럼 · 수작업 실크스크린 · 나무 손잡이 도장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-317"><strong>317</strong> · 거친 테두리 엠블럼 · 수작업 실크스크린 · 나무 손잡이 도장</a><br><sub>원본 사진은 그대로 두고, 주인공을 둥글고 조금 서툴게 다듬어 오래 손때 묻은 민예 토템처럼 만들어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-318"><img src="./assets/roster/318.jpg" alt="XXD Panel 318 · 색연필 풍경 · 거친 결 종이 평면 채색 · 빵집 종이봉투" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-318"><strong>318</strong> · 색연필 풍경 · 거친 결 종이 평면 채색 · 빵집 종이봉투</a><br><sub>원본 사진은 그대로 두고, 한 시절의 생활 분위기를 따뜻한 그림책풍의 작은 로고로 담아내요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-319"><img src="./assets/roster/319.jpg" alt="XXD Panel 319 · 풍경과 점 · 오일 파스텔 드라이 터치 · 거친 종이 캡션" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-319"><strong>319</strong> · 풍경과 점 · 오일 파스텔 드라이 터치 · 거친 종이 캡션</a><br><sub>원본 사진은 그대로 두고, 흰 종이 위에 시적인 작은 기호 하나와 은은한 두 번째 의미를 남겨요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-320"><img src="./assets/roster/320.jpg" alt="XXD Panel 320 · 황토빛 둥근 해 · 과슈 드라이 브러시 · 티백 주머니" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-320"><strong>320</strong> · 황토빛 둥근 해 · 과슈 드라이 브러시 · 티백 주머니</a><br><sub>원본 사진은 그대로 두고, 주인공을 실루엣을 우선한 캐릭터 마크 하나로 간결하게 담아요. 윤곽은 중간중간 끊겨도 괜찮아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-321"><img src="./assets/roster/321.jpg" alt="XXD Panel 321 · 별 모양 빛과 외딴 풍경 · 목판화 · 낡은 종이 책갈피" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-321"><strong>321</strong> · 별 모양 빛과 외딴 풍경 · 목판화 · 낡은 종이 책갈피</a><br><sub>원본 사진은 살리고, 주인공을 오래된 식물 도감이나 민속 도감에 들어갈 작은 삽화 한 점처럼 먹으로 찍어내요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-322"><img src="./assets/roster/322.jpg" alt="XXD Panel 322 · 색면 풍경 · 실크스크린 · 여행 가방 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-322"><strong>322</strong> · 색면 풍경 · 실크스크린 · 여행 가방 라벨</a><br><sub>원본 사진은 그대로 두고, 주인공을 먼저 형태로 즐긴 뒤 알아볼 수 있는 미드센추리 모던 기하학 심벌 하나로 재구성해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-323"><img src="./assets/roster/323.jpg" alt="XXD Panel 323 · 거친 섬유 종이 바탕 · 손그림 단선 윤곽 · 카페 컵받침" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-323"><strong>323</strong> · 거친 섬유 종이 바탕 · 손그림 단선 윤곽 · 카페 컵받침</a><br><sub>원본 사진은 그대로 두고, 주인공을 질감 있는 바탕 위에 흰 선 하나로 그려 작은 가게의 표식처럼 만들어요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-324"><img src="./assets/roster/324.jpg" alt="XXD Panel 324 · 거친 가장자리 풍경 · 파스텔 드라이 터치 · 수제 부적" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-324"><strong>324</strong> · 거친 가장자리 풍경 · 파스텔 드라이 터치 · 수제 부적</a><br><sub>원본 사진은 그대로 두고, 부적처럼 아주 작은 물건 하나에 커다란 감정을 담아요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-325"><img src="./assets/roster/325.jpg" alt="XXD Panel 325 · 거친 종이의 어두운 문양 · 실크스크린 판화 · 성냥갑 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-325"><strong>325</strong> · 거친 종이의 어두운 문양 · 실크스크린 판화 · 성냥갑 라벨</a><br><sub>원본 사진은 살리고, 주인공을 세월의 감각이 깃든 개인 신화의 토템 하나로 압축해요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-326"><img src="./assets/roster/326.jpg" alt="XXD Panel 326 · 마른 먹선 소형 토템 · 드라이 브러시 · 술항아리 봉인 종이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-326"><strong>326</strong> · 마른 먹선 소형 토템 · 드라이 브러시 · 술항아리 봉인 종이</a><br><sub>원본 사진은 그대로 두고, 주인공을 드라이 브러시와 분필로 만든 절제되고 거친 토템으로 다듬어 여백에 띄워요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-327"><img src="./assets/roster/327.jpg" alt="XXD Panel 327 · 마른 잉크 실루엣 · 리소 오버프린트 · 낡은 도서 대출 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-327"><strong>327</strong> · 마른 잉크 실루엣 · 리소 오버프린트 · 낡은 도서 대출 카드</a><br><sub>원본 사진은 그대로 두고, 주인공을 오래된 어린이 잡지에서 오려 낸 듯한 작은 인쇄 표식 하나로 줄여요.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-328"><img src="./assets/roster/328.jpg" alt="XXD Panel 328 · 굵은 글자와 간결한 그림 · 별색 오버프린트 · 여행 스티커" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-328"><strong>328</strong> · 굵은 글자와 간결한 그림 · 별색 오버프린트 · 여행 스티커</a><br><sub>원본 사진은 그대로 두고, 주인공을 다이컷 스티커처럼 보이는 복고풍 독립 출판물 배지 하나로 작게 담아요.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-329"><img src="./assets/roster/329.jpg" alt="XXD Panel 329 · 느긋한 가는 선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-329"><strong>329</strong> · 느긋한 가는 선</a><br><sub>원래 사진은 그대로 두고, 살짝 흔들리는 가는 선으로 조용하고 느긋한 작은 아이콘을 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-330"><img src="./assets/roster/330.jpg" alt="XXD Panel 330 · 나만의 소장품" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-330"><strong>330</strong> · 나만의 소장품</a><br><sub>원래 사진은 그대로 두고, 다이어리 귀퉁이에 누군가 한 사람만의 것이었을 듯한 작은 개인 표식을 남깁니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-331"><img src="./assets/roster/331.jpg" alt="XXD Panel 331 · 이야기책 테두리" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-331"><strong>331</strong> · 이야기책 테두리</a><br><sub>원래 사진은 그대로 두고, 가장자리가 이야기를 하고 가운데는 조용히 비어 있는 옛 이야기책 한 페이지로 다시 씁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-332"><img src="./assets/roster/332.jpg" alt="XXD Panel 332 · 이야기 유물 인장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-332"><strong>332</strong> · 이야기 유물 인장</a><br><sub>사진 속 주인공을 오래된 이야기책에서 남겨진 듯한 작은 인장으로 압축합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-333"><img src="./assets/roster/333.jpg" alt="XXD Panel 333 · 성스러운 기술 유물" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-333"><strong>333</strong> · 성스러운 기술 유물</a><br><sub>사진 속 주인공을 사라진 문명이 남긴 듯한 회로 부조의 작은 인장으로 압축합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-334"><img src="./assets/roster/334.jpg" alt="XXD Panel 334 · 신화 장서표" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-334"><strong>334</strong> · 신화 장서표</a><br><sub>사진 속 주인공을 가운데 기호 하나와 이를 둘러싼 같은 문양으로 된 신화풍 장서표로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-335"><img src="./assets/roster/335.jpg" alt="XXD Panel 335 · 언더그라운드 스탬프" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-335"><strong>335</strong> · 언더그라운드 스탬프</a><br><sub>사진 속 주인공을 아주 작게 줄여도 알아볼 수 있는 언더그라운드 스트리트 배지로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-336"><img src="./assets/roster/336.jpg" alt="XXD Panel 336 · 중축 신인" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-336"><strong>336</strong> · 중축 신인</a><br><sub>사진을 중심축과 겹겹의 틀 안에 놓인 고요하고 신비로운 형이상학적 작은 인장으로 만듭니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-337"><img src="./assets/roster/337.jpg" alt="XXD Panel 337 · 픽셀 잔해" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-337"><strong>337</strong> · 픽셀 잔해</a><br><sub>사진 속 주인공을 오래된 인터넷에서 파낸 뒤 표본 상자에 넣은 듯한 로파이 픽셀 조각으로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-338"><img src="./assets/roster/338.jpg" alt="XXD Panel 338 · 래스터 잔해 휘장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-338"><strong>338</strong> · 래스터 잔해 휘장</a><br><sub>사진 속 주인공을 강한 실루엣, 적은 정보, 단 하나의 이상점만 남긴 래스터 휘장으로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-339"><img src="./assets/roster/339.jpg" alt="XXD Panel 339 · 미래 성물" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-339"><strong>339</strong> · 미래 성물</a><br><sub>사진의 기운을 시간에 닳은 미래의 얕은 부조 기념 메달 하나로 담아냅니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-340"><img src="./assets/roster/340.jpg" alt="XXD Panel 340 · 시각적 특이점" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-340"><strong>340</strong> · 시각적 특이점</a><br><sub>사진을 거의 전부가 여백인 화면 속 아주 작은 흑백 표식 하나로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-341"><img src="./assets/roster/341.jpg" alt="XXD Panel 341 · 두 번째 세계" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-341"><strong>341</strong> · 두 번째 세계</a><br><sub>사진 속 가장 영리한 계기 하나가 중앙선을 넘어 종이 위에서 계속 일어나게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-342"><img src="./assets/roster/342.jpg" alt="XXD Panel 342 · 펀칭의 여운" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-342"><strong>342</strong> · 펀칭의 여운</a><br><sub>하나의 틀로 사진에 구멍을 내고, 빼낸 조각들을 단색 여백에 다시 모읍니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-343"><img src="./assets/roster/343.jpg" alt="XXD Panel 343 · 떠 있는 픽셀 그림 조각" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-343"><strong>343</strong> · 떠 있는 픽셀 그림 조각</a><br><sub>사진 속 주인공을 가운데 떠 있고 오른쪽 아래에 부드러운 그림자가 진 파스텔 픽셀 소품으로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-344"><img src="./assets/roster/344.jpg" alt="XXD Panel 344 · 미니어처 받침대" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-344"><strong>344</strong> · 미니어처 받침대</a><br><sub>사진 속 주인공을 발밑 땅 한 조각과 함께 잘라 둥근 받침대 위 미니어처 모형으로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-345"><img src="./assets/roster/345.jpg" alt="XXD Panel 345 · 어두운 바탕의 실루엣" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-345"><strong>345</strong> · 어두운 바탕의 실루엣</a><br><sub>사진 속 주인공과 곁의 몇 가지를 평면 실루엣으로 눌러 어두운 바탕 위에 한 무리로 겹쳐 세웁니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-346"><img src="./assets/roster/346.jpg" alt="XXD Panel 346 · 골유리 표지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-346"><strong>346</strong> · 골유리 표지</a><br><sub>사진 속 주인공을 촘촘한 세로 골유리 너머로 찍은 잡지 표지 같은 화면 가득한 클로즈업으로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-347"><img src="./assets/roster/347.jpg" alt="XXD Panel 347 · 의상 입은 작은 입상" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-347"><strong>347</strong> · 의상 입은 작은 입상</a><br><sub>사진 속 주인공을 정면으로 세우고 작은 의상을 입혀 길 떠나는 그림책 인물로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-348"><img src="./assets/roster/348.jpg" alt="XXD Panel 348 · 도감 점묘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-348"><strong>348</strong> · 도감 점묘</a><br><sub>사진 속 주인공을 오래된 박물 도감에 들여 한 가지 잉크 점만으로 표본화를 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-349"><img src="./assets/roster/349.jpg" alt="XXD Panel 349 · 조각 사각 섬" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-349"><strong>349</strong> · 조각 사각 섬</a><br><sub>사진 속 주인공과 발밑 땅 한 조각을 둥근 사각 블록으로 나눠 흰 바탕 위 작은 섬처럼 띄웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-350"><img src="./assets/roster/350.jpg" alt="XXD Panel 350 · 네온 정령" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-350"><strong>350</strong> · 네온 정령</a><br><sub>사진 속 한구석을 옅은 선화로 그리고, 주인공을 빛나는 무지개색 통통한 정령으로 바꿉니다.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>351–400</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-351"><img src="./assets/roster/351.jpg" alt="XXD Panel 351 · 마커 큰 글씨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-351"><strong>351</strong> · 마커 큰 글씨</a><br><sub>사진의 은유를 삐뚤빼뚤한 굵은 마커 글씨로 쓰고, 주인공을 낙서로 만들어 글자 속에서 놀게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-352"><img src="./assets/roster/352.jpg" alt="XXD Panel 352 · 검은 선 작은 풍경" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-352"><strong>352</strong> · 검은 선 작은 풍경</a><br><sub>사진 속 주인공과 곁의 작은 물건들을 큰 구름 아래 고요한 검은 선의 작은 풍경으로 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-353"><img src="./assets/roster/353.jpg" alt="XXD Panel 353 · 점묘 빛의 원뿔" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-353"><strong>353</strong> · 점묘 빛의 원뿔</a><br><sub>사진 속 주인공을 땅 위의 작은 각선 실루엣으로 누르고, 머리 위로 거대한 점묘 빛의 원뿔을 세웁니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-354"><img src="./assets/roster/354.jpg" alt="XXD Panel 354 · 굵은 먹선 낙서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-354"><strong>354</strong> · 굵은 먹선 낙서</a><br><sub>사진 속 주인공을 굵은 먹선으로 두른 통통한 간단한 형태로 그려 굵은 땅선 하나 위에 세웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-355"><img src="./assets/roster/355.jpg" alt="XXD Panel 355 · 눌러 새긴 큰 글자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-355"><strong>355</strong> · 눌러 새긴 큰 글자</a><br><sub>주인공을 땅 위의 작은 알갱이로 줄이고, 짧은 한 단어를 눌러 판 큰 글자로 가로지르게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-356"><img src="./assets/roster/356.jpg" alt="XXD Panel 356 · 거대 얼굴 엿보기" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-356"><strong>356</strong> · 거대 얼굴 엿보기</a><br><sub>사진 속 주인공을 지평선 너머로 얼굴을 내민 거인으로 키우고, 앞에는 쌀알만 한 사람만 남깁니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-357"><img src="./assets/roster/357.jpg" alt="XXD Panel 357 · 암실의 한 빛" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-357"><strong>357</strong> · 암실의 한 빛</a><br><sub>사진 속 주체를 아주 작게 줄여, 거의 검은 화면에서 유일한 부드러운 빛 앞에 낮게 둡니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-358"><img src="./assets/roster/358.jpg" alt="XXD Panel 358 · 스펙트럼 기록" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-358"><strong>358</strong> · 스펙트럼 기록</a><br><sub>사진 속 주인공을 따뜻한 빛에서 차가운 색으로 가라앉는 세로 안개로 모으고, 아주 가는 흰 궤도를 비스듬히 두릅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-359"><img src="./assets/roster/359.jpg" alt="XXD Panel 359 · 크레용 작은 세계" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-359"><strong>359</strong> · 크레용 작은 세계</a><br><sub>사진 속 주인공을 옅은 크레용 큰 실루엣 안에 넣고, 비율이 엉망인 작은 세계를 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-360"><img src="./assets/roster/360.jpg" alt="XXD Panel 360 · 파스텔 네모 집" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-360"><strong>360</strong> · 파스텔 네모 집</a><br><sub>사진 속 주인공을 파스텔 평칠 색면으로 만든 네모 건물 안에 넣고, 식물을 벽에서 자라게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-361"><img src="./assets/roster/361.jpg" alt="XXD Panel 361 · 그라데이션 색띠 아이콘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-361"><strong>361</strong> · 그라데이션 색띠 아이콘</a><br><sub>사진 속 주인공을 평칠한 작은 아이콘으로 만들어, 밝고 따뜻한색에서 어둡고 차가운색으로 내려가는 가로띠 오른쪽 위에 세웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-362"><img src="./assets/roster/362.jpg" alt="XXD Panel 362 · 모서리 계기판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-362"><strong>362</strong> · 모서리 계기판</a><br><sub>사진에서 가장 알아보기 쉬운 주체를 회색 선 배지로 줄여, 아래 한쪽 모서리에서 비스듬히 올라오는 옅은 원반 위에 놓습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-363"><img src="./assets/roster/363.jpg" alt="XXD Panel 363 · 백지 선묘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-363"><strong>363</strong> · 백지 선묘</a><br><sub>사진 속 공간은 두고, 주인공만 흰 종이로 바꿔 굵은 크레용으로 다시 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-364"><img src="./assets/roster/364.jpg" alt="XXD Panel 364 · 원점 광기둥" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-364"><strong>364</strong> · 원점 광기둥</a><br><sub>사진 속 주체를 크기가 다른 원점으로 모아 가느다란 형광 광기둥으로 점 격자 위에 고정합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-365"><img src="./assets/roster/365.jpg" alt="XXD Panel 365 · 연필 테두리 시 페이지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-365"><strong>365</strong> · 연필 테두리 시 페이지</a><br><sub>사진을 세로 프레임에 담아 삐져나온 연필선과 손글씨 메모로 따뜻한 백지의 시 페이지로 만듭니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-366"><img src="./assets/roster/366.jpg" alt="XXD Panel 366 · 세로 배열 점묘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-366"><strong>366</strong> · 세로 배열 점묘</a><br><sub>사진의 주체를 세로로 반복되는 청량한 점묘 큰 형태로 정리하고 따뜻한 세로선과 줄무늬 큰 제목을 더합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-367"><img src="./assets/roster/367.jpg" alt="XXD Panel 367 · 틀 밖 가는 선 시" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-367"><strong>367</strong> · 틀 밖 가는 선 시</a><br><sub>사진을 차가운 톤의 클로즈업 틀에 담고, 틀을 넘어가는 가는 선과 세로 제목, 짧은 시를 얹습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-368"><img src="./assets/roster/368.jpg" alt="XXD Panel 368 · 글자 빛원뿔" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-368"><strong>368</strong> · 글자 빛원뿔</a><br><sub>사진 속 주체를 어두운 바탕 아래의 작은 실루엣으로 누르고, 줄마다 넓어지는 같은 색 글자로 빛의 원뿔을 세웁니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-369"><img src="./assets/roster/369.jpg" alt="XXD Panel 369 · 어긋난 윤곽선 사진 오리기" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-369"><strong>369</strong> · 어긋난 윤곽선 사진 오리기</a><br><sub>사진 속 주체를 그대로 오려 표정과 동작을 과장하고, 엉뚱한 소품과 거친 어긋난 선으로 옅은 바탕 위에 띄웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-370"><img src="./assets/roster/370.jpg" alt="XXD Panel 370 · 임파스토 이중 색면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-370"><strong>370</strong> · 임파스토 이중 색면</a><br><sub>사진의 주색과 보조색, 공간의 흐름을 뽑아 나이프의 두꺼운 칠과 빗살 건필로 경계를 풀어낸 위아래 두 색면으로 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-371"><img src="./assets/roster/371.jpg" alt="XXD Panel 371 · 컷아웃 단선 작은 사람" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-371"><strong>371</strong> · 컷아웃 단선 작은 사람</a><br><sub>사진 속 주인공을 차가운 흰 바탕에 오려 두고, 손끝만 한 검은 단선 사람들과 어우러지게 합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-372"><img src="./assets/roster/372.jpg" alt="XXD Panel 372 · 떨리는 지평선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-372"><strong>372</strong> · 떨리는 지평선</a><br><sub>사진 속 주체를 떨리는 단선과 따뜻한 파스텔 톤으로 굽이치는 지평선 위의 소박한 작은 형체로 그려냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-373"><img src="./assets/roster/373.jpg" alt="XXD Panel 373 · 색면 흰 실루엣" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-373"><strong>373</strong> · 색면 흰 실루엣</a><br><sub>사진 속 특징적인 사물을 외곽선 없는 흰 실루엣으로 나누어 선명한 단색 바탕 위에 흩어 놓습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-374"><img src="./assets/roster/374.jpg" alt="XXD Panel 374 · 톱니별 컷아웃" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-374"><strong>374</strong> · 톱니별 컷아웃</a><br><sub>사진 속 주체를 정교하게 오려 크게 키운 뒤 따뜻한 크림 바탕에 평평하게 붙여 톱니별과 마커 글씨를 맞부딪힙니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-375"><img src="./assets/roster/375.jpg" alt="XXD Panel 375 · 흰 테두리 스티커 주석" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-375"><strong>375</strong> · 흰 테두리 스티커 주석</a><br><sub>주체와 바로 붙은 장면을 흰 테두리 스티커로 오려, 따뜻한 흰 바탕에 마커 제목과 대칭 주석을 더합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-376"><img src="./assets/roster/376.jpg" alt="XXD Panel 376 · 원색 오리기 큰글자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-376"><strong>376</strong> · 원색 오리기 큰글자</a><br><sub>사진 속 주체를 선명한 단색 종이오리기로 다듬어 통통 튀는 원색 손오리기 큰글자 사이를 가로지르게 엮습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-377"><img src="./assets/roster/377.jpg" alt="XXD Panel 377 · 색띠 반신 낙서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-377"><strong>377</strong> · 색띠 반신 낙서</a><br><sub>사진 속 인물과 사물을 익살스러운 작은 캐릭터로 의인화해 아래쪽 선명한 색띠 위로 상반신만 내밉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-378"><img src="./assets/roster/378.jpg" alt="XXD Panel 378 · 큰 글자에 얽힌 낙서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-378"><strong>378</strong> · 큰 글자에 얽힌 낙서</a><br><sub>사진 속 동작을 통통한 별색 입말 큰 글자로 쓰고, 흔들리는 단선 낙서를 글자 앞뒤로 얽어 일상 소극장으로 펼칩니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-379"><img src="./assets/roster/379.jpg" alt="XXD Panel 379 · 마른 붓 색면 선화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-379"><strong>379</strong> · 마른 붓 색면 선화</a><br><sub>사진 속 주체를 고른 검은 선으로 그려 마른 붓 색면 위에 띄우고, 손글씨 큰 제목과 두 줄 대화를 얹습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-380"><img src="./assets/roster/380.jpg" alt="XXD Panel 380 · 가로줄 크레용 수첩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-380"><strong>380</strong> · 가로줄 크레용 수첩</a><br><sub>사진 속 주체와 작은 물건 하나를 틀 밖으로 넘치는 크레용 낙서로 옮겨 파스텔 가로줄 위에 얹습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-381"><img src="./assets/roster/381.jpg" alt="XXD Panel 381 · 흔들선 네 칸 만화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-381"><strong>381</strong> · 흔들선 네 칸 만화</a><br><sub>위에는 사진을 남기고 아래에는 흔들리는 검은 선으로 일상의 네 칸 만화를 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-382"><img src="./assets/roster/382.jpg" alt="XXD Panel 382 · 세 칸 냉소 만화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-382"><strong>382</strong> · 세 칸 냉소 만화</a><br><sub>사진은 위에 남기고 주체와 동작을 아래 세 칸 만화로 풀어냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-383"><img src="./assets/roster/383.jpg" alt="XXD Panel 383 · 먹선 릴레이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-383"><strong>383</strong> · 먹선 릴레이</a><br><sub>사진의 주체와 동작을 흑백 선화 캐릭터들이 이어 가는 작은 희극으로 바꿉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-384"><img src="./assets/roster/384.jpg" alt="XXD Panel 384 · 가로틈 엿보기" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-384"><strong>384</strong> · 가로틈 엿보기</a><br><sub>위쪽은 사진으로 남기고, 아래쪽은 단색 가로줄의 쐐기 틈으로 주체를 드러냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-385"><img src="./assets/roster/385.jpg" alt="XXD Panel 385 · 한 줄 낙서 대화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-385"><strong>385</strong> · 한 줄 낙서 대화</a><br><sub>사진 속 주체를 물결치는 지평선 위에서 대화하는 간단한 캐릭터로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-386"><img src="./assets/roster/386.jpg" alt="XXD Panel 386 · 반전 아홉칸 캐릭터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-386"><strong>386</strong> · 반전 아홉칸 캐릭터</a><br><sub>사진 속 주체를 흑백 반전 캐릭터로 바꾸고 아홉 칸에서 조금씩 변주합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-387"><img src="./assets/roster/387.jpg" alt="XXD Panel 387 · 행진 낙서그림" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-387"><strong>387</strong> · 행진 낙서그림</a><br><sub>사진 속 주체를 옆으로 행진하는 순박한 작은 캐릭터들로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-388"><img src="./assets/roster/388.jpg" alt="XXD Panel 388 · 창틀 민예 문장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-388"><strong>388</strong> · 창틀 민예 문장</a><br><sub>사진의 공간과 주인공을 따뜻한 민예 문장으로 담아냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-389"><img src="./assets/roster/389.jpg" alt="XXD Panel 389 · 속마음 낙서 프레임" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-389"><strong>389</strong> · 속마음 낙서 프레임</a><br><sub>사진 속 한 장면을 큰 속마음 글씨와 작은 인물의 한마디로 만화처럼 바꿉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-390"><img src="./assets/roster/390.jpg" alt="XXD Panel 390 · 심드렁 크레용 낙서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-390"><strong>390</strong> · 심드렁 크레용 낙서</a><br><sub>위에는 사진을 남기고 아래에는 주체와 소품을 심드렁한 낙서로 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-391"><img src="./assets/roster/391.jpg" alt="XXD Panel 391 · 세 가지 아이콘화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-391"><strong>391</strong> · 세 가지 아이콘화</a><br><sub>사진의 주체를 서로 다른 세 가지 방식의 단색 아이콘으로 옮깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-392"><img src="./assets/roster/392.jpg" alt="XXD Panel 392 · 테이프 고정 콜라주" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-392"><strong>392</strong> · 테이프 고정 콜라주</a><br><sub>사진의 주체를 오려 내고 은회색 테이프를 비스듬히 붙여 고정합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-393"><img src="./assets/roster/393.jpg" alt="XXD Panel 393 · 깊이 시계 화면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-393"><strong>393</strong> · 깊이 시계 화면</a><br><sub>사진 속 주체를 가로로 펼쳐 흰 바탕의 큰 연한 시각 숫자 위에 겹칩니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-394"><img src="./assets/roster/394.jpg" alt="XXD Panel 394 · 비스듬히 누운 손그림 낙서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-394"><strong>394</strong> · 비스듬히 누운 손그림 낙서</a><br><sub>사진 속 주체를 편안하게 비스듬히 누운 낙서로 그리고 짧은 손글씨 속말을 더합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-395"><img src="./assets/roster/395.jpg" alt="XXD Panel 395 · 먹덩이 세 쌍둥이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-395"><strong>395</strong> · 먹덩이 세 쌍둥이</a><br><sub>사진의 주체를 무심한 표정의 흑백 마커 캐릭터 세 개로 쌓아 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-396"><img src="./assets/roster/396.jpg" alt="XXD Panel 396 · 크레용 일기" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-396"><strong>396</strong> · 크레용 일기</a><br><sub>위쪽에는 사진을 남기고 아래쪽에는 주제를 어린아이의 크레용 일기 그림으로 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-397"><img src="./assets/roster/397.jpg" alt="XXD Panel 397 · 흰 그림자의 이별" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-397"><strong>397</strong> · 흰 그림자의 이별</a><br><sub>사진을 차가운 회색 영화 스틸로 바꾸고, 한 주체를 빛나는 흰 부재로 드러냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-398"><img src="./assets/roster/398.jpg" alt="XXD Panel 398 · 느긋한 크레용극" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-398"><strong>398</strong> · 느긋한 크레용극</a><br><sub>사진은 위에 두고, 아래에는 주체를 느슨한 크레용 장면으로 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-399"><img src="./assets/roster/399.jpg" alt="XXD Panel 399 · 흔들먹 그림책" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-399"><strong>399</strong> · 흔들먹 그림책</a><br><sub>위쪽에는 사진을 남기고 아래쪽은 흔들리는 먹선과 한 가지 색으로 다시 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-400"><img src="./assets/roster/400.jpg" alt="XXD Panel 400 · 칼각 글자격자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-400"><strong>400</strong> · 칼각 글자격자</a><br><sub>사진의 주체를 단색 실루엣으로 줄이고 세로 대형 글자와 선 격자에 배치합니다.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>401–450</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-401"><img src="./assets/roster/401.jpg" alt="XXD Panel 401 · 역명판 선화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-401"><strong>401</strong> · 역명판 선화</a><br><sub>사진을 단색 선화 여행 포스터로 바꾸고 역명판 같은 큰 제목을 더합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-402"><img src="./assets/roster/402.jpg" alt="XXD Panel 402 · 백선 측량도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-402"><strong>402</strong> · 백선 측량도</a><br><sub>사진 속 주체를 검은 바탕의 흰 선 측량도로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-403"><img src="./assets/roster/403.jpg" alt="XXD Panel 403 · 공장 라벨 레터링" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-403"><strong>403</strong> · 공장 라벨 레터링</a><br><sub>사진 주체를 틀 밖으로 살짝 넘치는 평면 큰 형태로 그려 대칭 공장 라벨 글자로 감쌉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-404"><img src="./assets/roster/404.jpg" alt="XXD Panel 404 · 팝 글자 블록" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-404"><strong>404</strong> · 팝 글자 블록</a><br><sub>사진의 핵심 대상을 굵은 기하학 형태로 줄여 보색 글자 블록을 윤곽 따라 경쾌하게 엮습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-405"><img src="./assets/roster/405.jpg" alt="XXD Panel 405 · 어긋난 먹선 색면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-405"><strong>405</strong> · 어긋난 먹선 색면</a><br><sub>사진 속 주체를 크게 모따기한 원색 다각형으로 요약하고, 어긋난 굵은 먹선과 경쾌한 브랜드 글자로 꾸밉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-406"><img src="./assets/roster/406.jpg" alt="XXD Panel 406 · 이진수 색격자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-406"><strong>406</strong> · 이진수 색격자</a><br><sub>사진 속 주체를 차가운 옅은 회백색 바탕 위 고정폭 숫자와 선명한 색 칸의 픽셀 팝 그림으로 바꿉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-407"><img src="./assets/roster/407.jpg" alt="XXD Panel 407 · 픽셀 안내표식" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-407"><strong>407</strong> · 픽셀 안내표식</a><br><sub>위쪽에는 사진을 그대로 두고 아래쪽은 밝은 픽셀 색면과 검은 안내 라벨로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-408"><img src="./assets/roster/408.jpg" alt="XXD Panel 408 · 새까만 실루엣 · 1비트 비트맵 · 소프트웨어 박스" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-408"><strong>408</strong> · 새까만 실루엣 · 1비트 비트맵 · 소프트웨어 박스</a><br><sub>윗부분은 사진을 그대로 두고 아랫부분은 피사체를 흑백 비트맵 실루엣과 방사형 파편으로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-409"><img src="./assets/roster/409.jpg" alt="XXD Panel 409 · 느슨한 굵은선 낙서화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-409"><strong>409</strong> · 느슨한 굵은선 낙서화</a><br><sub>사진은 위에 남기고 아래의 주체를 따뜻한 굵은선 낙서 그림으로 바꿉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-410"><img src="./assets/roster/410.jpg" alt="XXD Panel 410 · 덤덤한 얼굴 행렬" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-410"><strong>410</strong> · 덤덤한 얼굴 행렬</a><br><sub>사진 속 주체와 물건을 덤덤한 얼굴의 캐릭터로 만들어 나란히 세웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-411"><img src="./assets/roster/411.jpg" alt="XXD Panel 411 · 느슨한 마커 속마음" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-411"><strong>411</strong> · 느슨한 마커 속마음</a><br><sub>사진의 주체를 느슨한 마커 낙서로 바꾸고 위트 있는 속마음을 더합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-412"><img src="./assets/roster/412.jpg" alt="XXD Panel 412 · 밝은 선 안내도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-412"><strong>412</strong> · 밝은 선 안내도</a><br><sub>사진 속 주체를 둥근 검은 선 그림으로 바꾸고 굵은 제목과 안내 라벨을 더합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-413"><img src="./assets/roster/413.jpg" alt="XXD Panel 413 · 익살 꼬마 유형표" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-413"><strong>413</strong> · 익살 꼬마 유형표</a><br><sub>사진의 주체와 동작을 익살스러운 성격 유형 카드 캐릭터로 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-414"><img src="./assets/roster/414.jpg" alt="XXD Panel 414 · 선묘 일기" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-414"><strong>414</strong> · 선묘 일기</a><br><sub>사진은 위에 남기고, 아래에는 주체와 동작을 흑백 그림일기로 그립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-415"><img src="./assets/roster/415.jpg" alt="XXD Panel 415 · 사선 띠 장면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-415"><strong>415</strong> · 사선 띠 장면</a><br><sub>위쪽은 사진으로 남기고 아래쪽은 주체를 어긋난 사선 띠 세 개로 다시 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-416"><img src="./assets/roster/416.jpg" alt="XXD Panel 416 · 거울 두장면 만화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-416"><strong>416</strong> · 거울 두장면 만화</a><br><sub>사진 속 주체를 두 상태가 뒤집히는 따뜻한 치비 만화로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-417"><img src="./assets/roster/417.jpg" alt="XXD Panel 417 · 깎아낸 한쌍 정물" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-417"><strong>417</strong> · 깎아낸 한쌍 정물</a><br><sub>사진 속 주제를 반쪽과 온전한 실물 한 쌍의 정물로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-418"><img src="./assets/roster/418.jpg" alt="XXD Panel 418 · 고요한 엠보싱" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-418"><strong>418</strong> · 고요한 엠보싱</a><br><sub>사진 속 주체를 옅은 단색의 압인 기하학 문양으로 바꿉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-419"><img src="./assets/roster/419.jpg" alt="XXD Panel 419 · 따뜻한 타이포 여행 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-419"><strong>419</strong> · 따뜻한 타이포 여행 포스터</a><br><sub>먼 풍경을 큰 세로 글자에 담고 주체가 글자 위로 겹치는 여행 편집 포스터로 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-420"><img src="./assets/roster/420.jpg" alt="XXD Panel 420 · 투톤 아치 포스터" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-420"><strong>420</strong> · 투톤 아치 포스터</a><br><sub>사진 속 주체를 파스텔 투톤 바탕에 세우고 큰 글자와 필기체 곡선으로 둘러쌉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-421"><img src="./assets/roster/421.jpg" alt="XXD Panel 421 · 투명 리본 회선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-421"><strong>421</strong> · 투명 리본 회선</a><br><sub>사진의 주제를 중심축을 감아 도는 빛 투과 리본 형태로 다시 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-422"><img src="./assets/roster/422.jpg" alt="XXD Panel 422 · 흔들선 흰덩이 군상" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-422"><strong>422</strong> · 흔들선 흰덩이 군상</a><br><sub>사진 속 인물과 사물을 불규칙한 흰 형태 주변의 엉뚱한 만화 캐릭터로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-423"><img src="./assets/roster/423.jpg" alt="XXD Panel 423 · 흰바탕 원형 낙서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-423"><strong>423</strong> · 흰바탕 원형 낙서</a><br><sub>위쪽에는 사진을 남기고 아래쪽에는 주체의 크롭과 원, 가는 낙서선을 엮습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-424"><img src="./assets/roster/424.jpg" alt="XXD Panel 424 · 안개창" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-424"><strong>424</strong> · 안개창</a><br><sub>사진 속 주제를 부드러운 단색 창에 띄우고 가벼운 궤도선을 겹칩니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-425"><img src="./assets/roster/425.jpg" alt="XXD Panel 425 · 탁본 소경" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-425"><strong>425</strong> · 탁본 소경</a><br><sub>사진의 질감을 대각선 탁본 색면으로 펼치고 따뜻한 종이 위에 작은 풍경을 놓습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-426"><img src="./assets/roster/426.jpg" alt="XXD Panel 426 · 크레용 속마음" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-426"><strong>426</strong> · 크레용 속마음</a><br><sub>사진은 위에 남기고, 아래에는 주체를 흔들리는 크레용 선으로 그려 한 곳만 선명하게 칠합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-427"><img src="./assets/roster/427.jpg" alt="XXD Panel 427 · 표면 속 장면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-427"><strong>427</strong> · 표면 속 장면</a><br><sub>주체 표면의 접사 배경 위에 전체 주체를 중앙에 배치합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-428"><img src="./assets/roster/428.jpg" alt="XXD Panel 428 · 두색 인장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-428"><strong>428</strong> · 두색 인장</a><br><sub>사진의 주체를 따뜻한 회백색 바탕의 사각 인장으로 모으고, 차가운 색은 글자와 선, 따뜻한 색은 주체에 씁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-429"><img src="./assets/roster/429.jpg" alt="XXD Panel 429 · 목판 반권" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-429"><strong>429</strong> · 목판 반권</a><br><sub>사진 속 주제를 흑백 목판으로 새겨 구멍 난 흰 반권으로 만들고 순흑 바닥에 띄웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-430"><img src="./assets/roster/430.jpg" alt="XXD Panel 430 · 먹붓 황력" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-430"><strong>430</strong> · 먹붓 황력</a><br><sub>위쪽은 사진을 남기고, 아래쪽은 흰 바탕의 먹붓 황력으로 주체를 먹 실루엣으로 모읍니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-431"><img src="./assets/roster/431.jpg" alt="XXD Panel 431 · 색바탕 흰 카드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-431"><strong>431</strong> · 색바탕 흰 카드</a><br><sub>사진 속 주체를 두 색의 평면으로 줄여, 선명한 색 바탕 위의 흰 카드에 올립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-432"><img src="./assets/roster/432.jpg" alt="XXD Panel 432 · 점토 부팅 화면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-432"><strong>432</strong> · 점토 부팅 화면</a><br><sub>사진 아래쪽을 광택 점토 상징으로 만들고, 돌출 도트 글자와 비스듬한 글자 띠를 얹습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-433"><img src="./assets/roster/433.jpg" alt="XXD Panel 433 · 선각 각인" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-433"><strong>433</strong> · 선각 각인</a><br><sub>사진 속 주체를 사각 도장의 기하 문장으로 모아, 굵은 양각선을 다른 색 점묘 위에 올립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-434"><img src="./assets/roster/434.jpg" alt="XXD Panel 434 · 천공 담채" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-434"><strong>434</strong> · 천공 담채</a><br><sub>사진 속 장면을 옅은 담채 천공 우표로 모으고, 달 소인과 짧은 주를 붙입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-435"><img src="./assets/roster/435.jpg" alt="XXD Panel 435 · 옅은 격자 실루엣" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-435"><strong>435</strong> · 옅은 격자 실루엣</a><br><sub>위에는 사진을 두고, 아래는 같은 색의 옅은 격자 위 꽉 찬 실루엣으로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-436"><img src="./assets/roster/436.jpg" alt="XXD Panel 436 · 캡슐 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-436"><strong>436</strong> · 캡슐 라벨</a><br><sub>위쪽은 사진을 두고, 아래쪽은 차가운 흰 모눈 위에 사물을 납작한 스티커와 캡슐 색띠로 줄입니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-437"><img src="./assets/roster/437.jpg" alt="XXD Panel 437 · 속 빈 단선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-437"><strong>437</strong> · 속 빈 단선</a><br><sub>위쪽은 사진을 두고, 아래쪽은 순백 위에 떠 있는 속 빈 단선과 겹쳐 쓴 속마음으로 줄입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-438"><img src="./assets/roster/438.jpg" alt="XXD Panel 438 · 군청 빈선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-438"><strong>438</strong> · 군청 빈선</a><br><sub>사진의 주체와 곁의 물건 하나를 군청 한 색의 빈 선으로 줄이고, 작은 게임 화면 같은 짧은 대사를 붙입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-439"><img src="./assets/roster/439.jpg" alt="XXD Panel 439 · 문답 지평선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-439"><strong>439</strong> · 문답 지평선</a><br><sub>사진 속 사람과 사물을 말하는 간결한 선으로 모아, 물결 지평선 위에서 묻고 답하게 합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-440"><img src="./assets/roster/440.jpg" alt="XXD Panel 440 · 가위 오린 스티커" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-440"><strong>440</strong> · 가위 오린 스티커</a><br><sub>사진 속 사물과 동작과 장면을 흰 바탕 위의 소박한 스티커 뭉치로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-441"><img src="./assets/roster/441.jpg" alt="XXD Panel 441 · 점눈 색띠" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-441"><strong>441</strong> · 점눈 색띠</a><br><sub>사진 속 주체와 전형적인 물건을 둥근 점눈 캐릭터로 바꿔, 색띠 위로 상반신만 내밉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-442"><img src="./assets/roster/442.jpg" alt="XXD Panel 442 · 흑백 동심원 · 클레이 렌더 · 현대 조각 좌대" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-442"><strong>442</strong> · 흑백 동심원 · 클레이 렌더 · 현대 조각 좌대</a><br><sub>사진 속 피사체를 작은 무광 단색 조각상으로 줄여 연한 웜그레이 배경 위 흑백 동심원 한가운데 세웁니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-443"><img src="./assets/roster/443.jpg" alt="XXD Panel 443 · 원반 실루엣" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-443"><strong>443</strong> · 원반 실루엣</a><br><sub>사진의 주체를 단색 실루엣으로 잘라 따뜻한 흰 바탕의 단단한 원반 위에 비스듬히 겹칩니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-444"><img src="./assets/roster/444.jpg" alt="XXD Panel 444 · 아치창 흰 궤도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-444"><strong>444</strong> · 아치창 흰 궤도</a><br><sub>사진에서 가장 분위기 있는 한 조각을 거의 검은 아치 창에 넣고, 가는 흰 궤도를 비스듬히 가로지르게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-445"><img src="./assets/roster/445.jpg" alt="XXD Panel 445 · 주홍 거대 숫자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-445"><strong>445</strong> · 주홍 거대 숫자</a><br><sub>위에는 사진을 남기고, 아래는 흰 바탕의 주홍 일력으로 바꾸며 왼쪽에 큰 숫자를 둡니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-446"><img src="./assets/roster/446.jpg" alt="XXD Panel 446 · 칸 명부" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-446"><strong>446</strong> · 칸 명부</a><br><sub>사진 속 물건을 같은 크기의 단색 선화 칸으로 나누고, 명찰처럼 세로 글자를 붙입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-447"><img src="./assets/roster/447.jpg" alt="XXD Panel 447 · 틀밖 고리글" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-447"><strong>447</strong> · 틀밖 고리글</a><br><sub>사진을 가운데 작은 흑백으로 오리고, 크림색 고리 글자가 틀을 넘어 가로지릅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-448"><img src="./assets/roster/448.jpg" alt="XXD Panel 448 · 따뜻한 두색 칸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-448"><strong>448</strong> · 따뜻한 두색 칸</a><br><sub>사진을 따뜻한 흰 바탕 위의 두 색 칸으로 나누고, 색칠과 여백을 바둑판처럼 엇갈리게 둡니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-449"><img src="./assets/roster/449.jpg" alt="XXD Panel 449 · 속 빈 떨림선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-449"><strong>449</strong> · 속 빈 떨림선</a><br><sub>사진 속 주체를 속이 빈 떨리는 선으로 줄이고, 아래에 기록 카드의 짧은 낱말과 번호를 둡니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-450"><img src="./assets/roster/450.jpg" alt="XXD Panel 450 · 형광 도트 글자" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-450"><strong>450</strong> · 형광 도트 글자</a><br><sub>사진 속 주체를 단일한 형광 따뜻한 색으로 오려 내 차가운 회색 위의 검은 도트 글자에 엮습니다.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>451–500</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-451"><img src="./assets/roster/451.jpg" alt="XXD Panel 451 · 등각 단면도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-451"><strong>451</strong> · 등각 단면도</a><br><sub>사진 속 주체를 단색 등각 선화로 줄이고, 왼쪽 색띠와 규격표로 균형을 잡습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-452"><img src="./assets/roster/452.jpg" alt="XXD Panel 452 · 컬러 띠 3연 태그 · 네거티브 반전 · 옛 상자 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-452"><strong>452</strong> · 컬러 띠 3연 태그 · 네거티브 반전 · 옛 상자 라벨</a><br><sub>사진을 따뜻한 흰 바탕 위 오블리크 줄무늬 아이콘으로 정리하고, 가운데 하나만 네거티브 반전으로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-453"><img src="./assets/roster/453.jpg" alt="XXD Panel 453 · 여섯 칸 소멸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-453"><strong>453</strong> · 여섯 칸 소멸</a><br><sub>사진의 주체를 한 색 띠 속 흰 실루엣으로 줄이고, 칸마다 부서뜨려 기하학적 면으로 녹입니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-454"><img src="./assets/roster/454.jpg" alt="XXD Panel 454 · 점선 상형" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-454"><strong>454</strong> · 점선 상형</a><br><sub>사진 속 주체와 동작과 사물을 단색 상형으로 모아 점선 꺾은선으로 잇습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-455"><img src="./assets/roster/455.jpg" alt="XXD Panel 455 · 바둑판 픽셀" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-455"><strong>455</strong> · 바둑판 픽셀</a><br><sub>사진 속 주체를 차가운 흰 화면 위의 초기 컴퓨터 비트맵으로 모으고, 중심축에 격자 덩어리를 놓습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-456"><img src="./assets/roster/456.jpg" alt="XXD Panel 456 · 흰 실루엣 색면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-456"><strong>456</strong> · 흰 실루엣 색면</a><br><sub>사진 속 주체를 순백 실루엣으로 누르고, 따뜻한 기하 색면으로 잡지 표지처럼 구성합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-457"><img src="./assets/roster/457.jpg" alt="XXD Panel 457 · 칸 단면도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-457"><strong>457</strong> · 칸 단면도</a><br><sub>주체와 전형적인 물건을 대칭의 흰 형태로 모아 단색 바탕에서 칸으로 나눕니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-458"><img src="./assets/roster/458.jpg" alt="XXD Panel 458 · 형광 빗금" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-458"><strong>458</strong> · 형광 빗금</a><br><sub>사진 속 주체를 직선과 원과 반원호로 줄여 형광 빗금의 색면 위에 올립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-459"><img src="./assets/roster/459.jpg" alt="XXD Panel 459 · 베이지 가로띠" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-459"><strong>459</strong> · 베이지 가로띠</a><br><sub>사진의 주체와 공간을 따뜻한 베이지 바탕의 단단한 색띠로 모읍니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-460"><img src="./assets/roster/460.jpg" alt="XXD Panel 460 · 담채 안내도" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-460"><strong>460</strong> · 담채 안내도</a><br><sub>사진의 위쪽은 두고, 아래쪽을 담채 평칠의 선묘 안내도로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-461"><img src="./assets/roster/461.jpg" alt="XXD Panel 461 · 단면 칸막이" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-461"><strong>461</strong> · 단면 칸막이</a><br><sub>위는 사진을 두고, 아래는 들쭉날쭉한 칸으로 잘라 작은 일상을 담고, 간판형 제목을 받칩니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-462"><img src="./assets/roster/462.jpg" alt="XXD Panel 462 · 겹친 선망" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-462"><strong>462</strong> · 겹친 선망</a><br><sub>사진의 주체를 판과 가는 막대로 모아, 색 선망을 겹쳐 굵은 검은 지평선 위에 세웁니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-463"><img src="./assets/roster/463.jpg" alt="XXD Panel 463 · 온회색 음형" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-463"><strong>463</strong> · 온회색 음형</a><br><sub>사진 속 주체를 따뜻한 회색 바탕 위의 단색 기하 조각으로 모으고, 바탕색이 부피를 채웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-464"><img src="./assets/roster/464.jpg" alt="XXD Panel 464 · 노드선 실루엣" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-464"><strong>464</strong> · 노드선 실루엣</a><br><sub>사진 속 주체를 짙은 검은 실루엣으로 모으고, 주변 사물은 가는 선과 마디의 그물로 풉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-465"><img src="./assets/roster/465.jpg" alt="XXD Panel 465 · 코발트 입면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-465"><strong>465</strong> · 코발트 입면</a><br><sub>사진을 눈높이 정면 소경으로 모아 선명한 코발트 선으로만 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-466"><img src="./assets/roster/466.jpg" alt="XXD Panel 466 · 등각 절개" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-466"><strong>466</strong> · 등각 절개</a><br><sub>사진 속 공간을 위에서 열어 따뜻한 회베이지 바닥에 등각 선묘의 칸으로 놓습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-467"><img src="./assets/roster/467.jpg" alt="XXD Panel 467 · 단색 입면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-467"><strong>467</strong> · 단색 입면</a><br><sub>사진을 따뜻한 회색 바탕의 단색 정면 선묘로 줄이고, 제목 글자를 사물 위에 다시 새깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-468"><img src="./assets/roster/468.jpg" alt="XXD Panel 468 · 음각 점판" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-468"><strong>468</strong> · 음각 점판</a><br><sub>사진 속 주체를 따뜻한 미색 바탕의 단색 기하 형태로 모으고, 파낸 흰 선과 점으로 새깁니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-469"><img src="./assets/roster/469.jpg" alt="XXD Panel 469 · 한 줄 세 장면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-469"><strong>469</strong> · 한 줄 세 장면</a><br><sub>사진을 한 지평선 위의 단색 세 장면으로 줄이고, 아래에 굵은 둥근 글자를 둡니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-470"><img src="./assets/roster/470.jpg" alt="XXD Panel 470 · 주홍 선묘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-470"><strong>470</strong> · 주홍 선묘</a><br><sub>아래쪽을 따뜻한 베이지 바탕 위의 작은 주홍 선묘로 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-471"><img src="./assets/roster/471.jpg" alt="XXD Panel 471 · 엇단 등각" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-471"><strong>471</strong> · 엇단 등각</a><br><sub>위쪽은 사진을 두고, 아래쪽은 따뜻한 흰 바탕의 단색 등각 엇단으로 다시 그립니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-472"><img src="./assets/roster/472.jpg" alt="XXD Panel 472 · 차가운 흰 겹선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-472"><strong>472</strong> · 차가운 흰 겹선</a><br><sub>사진을 차가운 흰 바탕의 단색 선으로 모아 밝은 도시 전경으로 겹칩니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-473"><img src="./assets/roster/473.jpg" alt="XXD Panel 473 · 흰 틈 색무늬" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-473"><strong>473</strong> · 흰 틈 색무늬</a><br><sub>사진 속 주체를 흰 틈으로 나눈 선명한 기하 무늬로 풀어 순백 바탕에 빈틈없이 엮습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-474"><img src="./assets/roster/474.jpg" alt="XXD Panel 474 · 색면 아치 칸" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-474"><strong>474</strong> · 색면 아치 칸</a><br><sub>사진 속 주체와 사물을 겹친 아치 칸에 담아, 윤곽선 없는 선명한 평칠 일러스트로 바꿉니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-475"><img src="./assets/roster/475.jpg" alt="XXD Panel 475 · 따뜻한 흰 그림자면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-475"><strong>475</strong> · 따뜻한 흰 그림자면</a><br><sub>사진 속 주체와 빛그림자를 따뜻한 흰 바탕 위의 단색 그림자 면으로 모아, 여백으로 부피를 드러냅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-476"><img src="./assets/roster/476.jpg" alt="XXD Panel 476 · 아치 손글씨 · 어긋난 평면 채색 · 작은 원형 거울 뒷면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-476"><strong>476</strong> · 아치 손글씨 · 어긋난 평면 채색 · 작은 원형 거울 뒷면</a><br><sub>사진 속 주인공을 순백 바탕 위 떨리는 검은 선화로 간추리고, 연한 색의 어긋난 평면 채색으로 환하게 살리고, 위쪽에 짧은 아치형 다이어리 제목을 얹습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-477"><img src="./assets/roster/477.jpg" alt="XXD Panel 477 · 고리선 스토리보드" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-477"><strong>477</strong> · 고리선 스토리보드</a><br><sub>사진 속 요소를 따뜻한 흰 바탕의 둥근 컷으로 나누어 고리선으로 잇고, 아래에 체크 표를 놓습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-478"><img src="./assets/roster/478.jpg" alt="XXD Panel 478 · 납작펜 격자 휘장" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-478"><strong>478</strong> · 납작펜 격자 휘장</a><br><sub>사진 속 주체와 움직임을 단색 납작펜 형태로 요약해 옅고 따뜻한 바탕의 가는 선 격자 휘장에 담습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-479"><img src="./assets/roster/479.jpg" alt="XXD Panel 479 · 눈금자 색면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-479"><strong>479</strong> · 눈금자 색면</a><br><sub>사진 속 주체를 따뜻한 흰 바탕의 선명한 색면으로 모아 빗금 눈금띠와 앵커 틀, 각도 호로 갈라 표시합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-480"><img src="./assets/roster/480.jpg" alt="XXD Panel 480 · 기하 오려붙임 페이지" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-480"><strong>480</strong> · 기하 오려붙임 페이지</a><br><sub>사진 속 주체를 따뜻한 흰 바탕의 윤곽 없는 기하 오려붙임으로 요약해 여백 있는 책 페이지처럼 엮습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-481"><img src="./assets/roster/481.jpg" alt="XXD Panel 481 · 다면 슬라이스" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-481"><strong>481</strong> · 다면 슬라이스</a><br><sub>사진을 순백 바탕에 떠 있는 다면 축측 슬라이스로 정리하고, 왼쪽 위에 가는 제목 틀을 얹습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-482"><img src="./assets/roster/482.jpg" alt="XXD Panel 482 · 색면 세로 음형" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-482"><strong>482</strong> · 색면 세로 음형</a><br><sub>사진 속 주체를 선명한 순색면 위의 평칠 기하 실루엣으로 줄이고, 밝은 음형을 바닥 띠까지 세로로 가릅니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-483"><img src="./assets/roster/483.jpg" alt="XXD Panel 483 · 흰 틈 검은 블록" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-483"><strong>483</strong> · 흰 틈 검은 블록</a><br><sub>사진 속 주체를 순백 바탕의 경사 축측 검은 블록으로 모으고, 흰 틈으로 입체를 드러내며 한 가지 선명한 색으로 밝힙니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-484"><img src="./assets/roster/484.jpg" alt="XXD Panel 484 · 색겹침 블록" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-484"><strong>484</strong> · 색겹침 블록</a><br><sub>사진 속 주체와 사물을 순백 바탕의 바우하우스 기하 블록으로 맞춰 겹친 자리마다 색을 바꿉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-485"><img src="./assets/roster/485.jpg" alt="XXD Panel 485 · 사선 분할 점묘" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-485"><strong>485</strong> · 사선 분할 점묘</a><br><sub>사진 속 주체를 아주 가는 먹선으로 그려 비스듬히 나뉜 두 색 바탕과 번지는 점묘 위에 올립니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-486"><img src="./assets/roster/486.jpg" alt="XXD Panel 486 · 빗나간 색면 선화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-486"><strong>486</strong> · 빗나간 색면 선화</a><br><sub>사진 속 주체를 순백 바탕의 굵은 검은 선화로 옮기고, 빗나간 각진 색면과 작은 기호를 더합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-487"><img src="./assets/roster/487.jpg" alt="XXD Panel 487 · 겹원 물결띠" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-487"><strong>487</strong> · 겹원 물결띠</a><br><sub>사진의 주체와 리듬을 순백 바탕 위의 선명한 겹원 물결띠와 점, 뾰족한 방사 빛살로 다시 짭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-488"><img src="./assets/roster/488.jpg" alt="XXD Panel 488 · 음각 목판화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-488"><strong>488</strong> · 음각 목판화</a><br><sub>사진을 따뜻한 흰 바탕 위 살짝 기운 단색 면에 담아, 음각 흰 실루엣과 거친 칼자국의 북유럽 목판화로 옮깁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-489"><img src="./assets/roster/489.jpg" alt="XXD Panel 489 · 두 색 단면" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-489"><strong>489</strong> · 두 색 단면</a><br><sub>사진의 주체를 선명한 단색 바탕 위 순백의 큰 형태와 사다리꼴 받침으로 모아 아주 가는 선으로 나눕니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-490"><img src="./assets/roster/490.jpg" alt="XXD Panel 490 · 틀 넘은 평면 티켓" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-490"><strong>490</strong> · 틀 넘은 평면 티켓</a><br><sub>사진 속 주체를 둥근 평면 채색으로 담아, 색 바탕 위 둥근 모서리 티켓의 밝은 창 밖으로 내밀게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-491"><img src="./assets/roster/491.jpg" alt="XXD Panel 491 · 보송한 오일파스텔" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-491"><strong>491</strong> · 보송한 오일파스텔</a><br><sub>사진 속 주체를 콩눈과 호선이 담긴 보송한 오일파스텔 형태로 줄여, 사선 면 뒤에서 틀 밖으로 고개를 내밀게 합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-492"><img src="./assets/roster/492.jpg" alt="XXD Panel 492 · 색바탕 평칠 그림책" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-492"><strong>492</strong> · 색바탕 평칠 그림책</a><br><sub>사진 속 주체와 사물을 선명한 단색 바탕 위 윤곽선 없는 평칠 덩어리로 모아 같은 계열의 타원 그림자 위에 얹습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-493"><img src="./assets/roster/493.jpg" alt="XXD Panel 493 · 커다란 파스텔 품" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-493"><strong>493</strong> · 커다란 파스텔 품</a><br><sub>사진 속 풍경을 따뜻한 크림 바탕의 보드라운 파스텔로 바꾸고, 커다란 물상이 작은 중심을 감쌉니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-494"><img src="./assets/roster/494.jpg" alt="XXD Panel 494 · 초점 흐림과 원호 도해" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-494"><strong>494</strong> · 초점 흐림과 원호 도해</a><br><sub>사진 속 주체를 옅은 파스텔 안개 그림자로 흐리고, 진한 먹빛 극세 원호와 점선으로 스위스풍 도해로 엮습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-495"><img src="./assets/roster/495.jpg" alt="XXD Panel 495 · 단색 마커 낙서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-495"><strong>495</strong> · 단색 마커 낙서</a><br><sub>사진 속 주체를 밝은 흰 바탕 위 선명한 단색 마커 낙서로 그리고, 같은 펜의 속마음을 흩어 적습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-496"><img src="./assets/roster/496.jpg" alt="XXD Panel 496 · 틀을 넘는 단선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-496"><strong>496</strong> · 틀을 넘는 단선</a><br><sub>사진을 순백 바탕의 간결한 윤곽과 평칠로 다듬고, 가는 검은 틀을 넘어 감기는 선명한 단선으로 작은 주체를 잇습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-497"><img src="./assets/roster/497.jpg" alt="XXD Panel 497 · 단채 먹선" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-497"><strong>497</strong> · 단채 먹선</a><br><sub>사진 속 주체와 사물을 순백 바탕의 떨리는 먹선과 단색 파스텔, 부분 먹점으로 옮기고 위쪽에 같은 펜의 속마음을 띄웁니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-498"><img src="./assets/roster/498.jpg" alt="XXD Panel 498 · 뭉툭선 포인트 색" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-498"><strong>498</strong> · 뭉툭선 포인트 색</a><br><sub>사진 속 주체를 차가운 흰 바탕의 뭉툭한 검은 선화로 간추리고, 한 곳의 선명한 색과 두 줄 전시 주석을 얹습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-499"><img src="./assets/roster/499.jpg" alt="XXD Panel 499 · 평칠 격자선 도감" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-499"><strong>499</strong> · 평칠 격자선 도감</a><br><sub>사진을 따뜻한 백색 바탕의 무윤곽 평칠 주도와 백묘 선격자로 정리해, 오른쪽으로 치우친 십자 괘선의 일본풍 도감 카드로 엮습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-500"><img src="./assets/roster/500.jpg" alt="XXD Panel 500 · 마른 크레용 메모" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-500"><strong>500</strong> · 마른 크레용 메모</a><br><sub>사진의 배경을 비우고 순백 바탕에 끊긴 목탄선과 마른 크레용으로 그려, 왼쪽에 비스듬한 수첩 메모를 곁들입니다.</sub></td>
  </tr>
</table>

</details>

<details>
<summary><strong>501–514</strong></summary>

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-501"><img src="./assets/roster/501.jpg" alt="XXD Panel 501 · 흑백 크레용 작은 풍경" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-501"><strong>501</strong> · 흑백 크레용 작은 풍경</a><br><sub>사진 속 일상을 순백 바탕 위 흑백 크레용 작은 덩어리로 옮겨, 검은 면과 속 빈 윤곽이 번갈아 드러납니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-502"><img src="./assets/roster/502.jpg" alt="XXD Panel 502 · 도트 바탕 흔들선 수첩" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-502"><strong>502</strong> · 도트 바탕 흔들선 수첩</a><br><sub>사진을 따뜻한 흰 미세 도트 바탕에 옮겨 뭉툭한 흔들선, 살짝 어긋난 평칠과 손글씨 메모로 일상 수첩을 만듭니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-503"><img src="./assets/roster/503.jpg" alt="XXD Panel 503 · 흰 테두리 도트 콜라주" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-503"><strong>503</strong> · 흰 테두리 도트 콜라주</a><br><sub>사진 속 주체를 굵은 흑백 도트와 넓은 흰 테두리 컷아웃으로 오려, 선명한 곡선 띠와 전시 라벨 글씨를 더합니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-504"><img src="./assets/roster/504.jpg" alt="XXD Panel 504 · 두 색 줄무늬 수기" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-504"><strong>504</strong> · 두 색 줄무늬 수기</a><br><sub>사진을 따뜻한 흰 바탕 위 굵은 검은 선과 선명한 가로줄 마카 그림으로 바꾸고 짧은 손글씨 메모를 얹습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-505"><img src="./assets/roster/505.jpg" alt="XXD Panel 505 · 글자틀 단선화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-505"><strong>505</strong> · 글자틀 단선화</a><br><sub>사진을 따뜻한 흰 바탕의 단색 속빈 등폭 단선화로 요약하고, 위아래에 네모틀 제목과 전시 라벨을 놓습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-506"><img src="./assets/roster/506.jpg" alt="XXD Panel 506 · 망점 세로창" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-506"><strong>506</strong> · 망점 세로창</a><br><sub>사진 주체를 근경으로 추려 어긋난 둥근 세로 띠와 원창에 단색 굵은 망점으로 담습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-507"><img src="./assets/roster/507.jpg" alt="XXD Panel 507 · 부분 채색 단일선화" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-507"><strong>507</strong> · 부분 채색 단일선화</a><br><sub>사진 속 주체를 따뜻한 흰 바탕의 굵은 검은 단일선 낙서로 옮기고, 초점에만 마른 평칠 색과 위아래 손글씨 제목을 더합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-508"><img src="./assets/roster/508.jpg" alt="XXD Panel 508 · 물방울 컷아웃 스텐실" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-508"><strong>508</strong> · 물방울 컷아웃 스텐실</a><br><sub>사진을 엇갈린 물방울 흰 바탕의 일본식 스텐실 평칠로 바꾸고, 오려낸 틈으로 물방울이 이어져 비칩니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-509"><img src="./assets/roster/509.jpg" alt="XXD Panel 509 · 떨림선 전시 라벨" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-509"><strong>509</strong> · 떨림선 전시 라벨</a><br><sub>사진 속 주체를 옅고 따뜻한 바탕의 작은 떨림선 백묘로 줄이고, 같은 펜으로 제목과 전시 주석을 적습니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-510"><img src="./assets/roster/510.jpg" alt="XXD Panel 510 · 망점 컷아웃 콜라주" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-510"><strong>510</strong> · 망점 컷아웃 콜라주</a><br><sub>사진 속 주체를 흑백 망점 컷아웃으로 오려 손그림 소품을 붙이고, 따뜻한 흰 바탕의 파스텔 콜라주로 엮습니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-511"><img src="./assets/roster/511.jpg" alt="XXD Panel 511 · 팝 색조각 낙서" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-511"><strong>511</strong> · 팝 색조각 낙서</a><br><sub>사진 속 주체를 굵은 검은 먹선 낙서로 간추려, 선명한 다각형 색조각 위에 경쾌하게 콜라주합니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-512"><img src="./assets/roster/512.jpg" alt="XXD Panel 512 · 칠흑 안개와 별빛 섬광" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-512"><strong>512</strong> · 칠흑 안개와 별빛 섬광</a><br><sub>사진 속 주체를 칠흑 바탕 위 빛나는 안개 실루엣으로 바꾸고, 선명하고 날카로운 별빛 섬광으로 세로로 가릅니다.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-513"><img src="./assets/roster/513.jpg" alt="XXD Panel 513 · 체커보드 팝 콜라주" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-513"><strong>513</strong> · 체커보드 팝 콜라주</a><br><sub>사진 속 주체를 사실적으로 오려 순백 바탕의 이중 호 체커보드 앞에 얹고, 플랫 낙서와 스티커풍 글자를 곁들입니다.</sub></td>
    <td width="33%" valign="top"><a href="https://github.com/nevertoday/xxd-panel-514"><img src="./assets/roster/514.jpg" alt="XXD Panel 514 · 엉킨 선과 꺾인 색띠" width="100%"></a><br><a href="https://github.com/nevertoday/xxd-panel-514"><strong>514</strong> · 엉킨 선과 꺾인 색띠</a><br><sub>사진의 초점을 색선과 먹선의 엉킨 실타래로 풀고, 나머지를 꺾인 색띠와 흰 여백 구멍으로 그립니다.</sub></td>
  </tr>
</table>

</details>

<!-- xxd-soldier-roster:end -->

## 자주 묻는 질문

**스타일을 전부 설치해야 하나요?** 아니요. 마음에 드는 것만 설치하면 됩니다. 설치하지 않은 스타일도 "미설치"로 표시해 소개·추천하며, 설치하면 이미지를 만들 수 있습니다.

**어떤 스타일이 맞는지 어떻게 판단하나요?** 사진에 무엇이 있는지(주인공, 장면, 색, 글자)와 말해 준 용도·느낌을 각 스타일의 설명과 비교해 고르고, 이유를 알려 줍니다. 사람의 외모로 국적이나 취향을 추측하지 않습니다.

**스타일이 섞이지 않나요?** 섞이지 않습니다. 이미지 한 장은 스타일 하나에만 넘어가고, 그 스타일의 원본 프롬프트로 그려집니다.

**스타일을 바로 쓰는 것과 무엇이 다른가요?** 원하는 스타일이 정해져 있다면 그 번호의 Skill을 바로 쓰는 게 가장 빠릅니다. 아직 못 정했거나 비교하고 싶거나 폴더 전체를 처리할 때 총목록을 쓰세요.

**여러 장을 한꺼번에 하면 섞이지 않나요?** 섞이지 않습니다. 사진마다 따로 생성하고 다른 사진의 색, 글자, 구도를 빌리지 않습니다. 설정은 한 번만 묻습니다.

**제 사진은 어디로 가나요?** 에이전트가 쓰는 이미지 모델로만 갑니다. Skill은 다른 곳에 올리지 않고 접속 주소나 키도 표시하지 않습니다.

## 이미지 생성 설정

`gpt-image-2`(또는 호환 모델)를 제공하는 OpenAI 호환 API와 그 API 키가 필요합니다. 아래 방법은 별도 설정을 만들어 Codex 자체 설정에는 영향을 주지 않습니다:

```bash
mkdir -p ~/.xxd-imagegen
cat > ~/.xxd-imagegen/config.toml <<'EOF'
model_provider = "image"

[model_providers.image]
base_url = "https://api.openai.com/v1"   # 또는 호환 엔드포인트
env_key = "XXD_IMAGE_API_KEY"
EOF

# ~/.zshrc 또는 ~/.bashrc에 넣어 에이전트도 읽을 수 있게
echo 'export XXD_IMAGEGEN_CODEX_DIR=~/.xxd-imagegen' >> ~/.zshrc
echo 'export XXD_IMAGE_API_KEY=내-키' >> ~/.zshrc
```

터미널과 에이전트를 다시 연 뒤, 이 Skill 폴더에서 한 번 확인하세요:

```bash
python3 scripts/canonical/configured_imagegen.py probe
```

`"ok":true`가 나오면 성공입니다. 사용 가능 여부만 보여 주고 주소나 키는 출력하지 않습니다. Codex가 이미 호환 API로 이미지를 만들고 있다면 이 단계는 필요 없습니다.

## 파라미터

총목록은 개별 스타일과 같은 생성 파라미터(`--mode` `--size` `--text` `--locale` `--wallpaper` `--out`)를 받아 각 스타일에 그대로 넘깁니다. 자세한 내용은 아무 스타일 README의 "파라미터 목록"을 보세요. `--prefs last|edit|new|off|clear`로 지난번 설정을 쓰거나, 고치거나, 무시할 수도 있습니다. 레이아웃, 크기, 글자 방식과 언어만 기억하고 사진, 문구, 고른 스타일, 키는 저장하지 않습니다.

## 관리자용

이 저장소에는 전체 시리즈가 함께 쓰는 규칙과 스크립트도 있으며, 각 스타일 저장소에 사본이 있습니다.

| 파일 | 용도 |
|---|---|
| `references/soldier-runtime.md` | 모든 스타일이 함께 쓰는 생성 규칙. 각 스타일 저장소로 동기화 |
| `references/panel-catalog.md` | 추천과 검색을 위한 번호 목록. 이미지 생성 프롬프트가 아님 |
| `references/readme-profile-guide.md` | 스타일의 `readme-profile.json` 작성법 |
| `scripts/build_soldier_readme.py` | 프로필로 5개 언어 README, SKILL 설명, `openai.yaml` 생성 |
| `scripts/build_general_readme.py` | 이 페이지와 스타일 목록 생성 |
| `scripts/soldier_runtime.py` | 공통 규칙과 스크립트를 모든 스타일 저장소에 동기화하고 검사 |
| `scripts/readme_ads.py` | 스타일 README의 광고 블록 검사 |
| `scripts/brief_intake.py` | 새 스타일을 만들기 전에 원본 프롬프트 검사(알려 주기만 하고 고치지 않음) |
| `scripts/unsplash_sample_sources.py` | 샘플용 Unsplash 사진 고르기 |

<!-- xxd-general-ads:start -->
## 광고 정보｜XXD 유료 서비스 및 멤버십

> **광고 및 상업 정보 고지:** 아래 QR 코드, 멤버십, 유료 서비스 링크는 샤오샤오둥의 광고 정보입니다. 스캔이나 구매는 전적으로 자율이며 이 프로젝트의 접근과 사용에 영향을 주지 않습니다.

모든 장군 총지휘 Skills는 연 699위안 통합 멤버십 혜택에 포함되어 있어 별도로 구매할 필요가 없습니다. [WeChat](https://xiaoxiaodong.pages.dev/assets/wechat-qr.png)

## 지식성구＋회원 프롬프트 라이브러리＋모든 장군 Skills 멤버십 · 연 699위안

[지식성구](https://wx.zsxq.com/group/15554814142882), [샤오샤오둥 회원 프롬프트 라이브러리](https://vip.xiaoxiaodong.ai/), 모든 장군 Skills 멤버십은 하나로 묶인 동일한 혜택입니다. **한 번의 연회비로 세 가지가 모두 활성화되며 중복 결제할 필요가 없습니다.** 지식성구에서 가입한 뒤 샤오샤오둥에게 WeChat으로 연락하면 회원 프롬프트 라이브러리 교환 코드를 받을 수 있습니다. 회원 프롬프트 라이브러리에서 직접 가입한 뒤에는 WeChat으로 연락해 지식성구에 들어가고 모든 장군 Skills 멤버십 혜택을 활성화할 수 있습니다.
<!-- xxd-general-ads:end -->

## 라이선스

**비상업적 이용은 무료이며, 상업적 이용은 별도 허가가 필요합니다.** 이 프로젝트(Skill, 원본 프롬프트, 스크립트, 문서)는 [PolyForm Noncommercial 1.0.0](LICENSE)을 따릅니다. 소스는 공개되어 있지만 OSI가 정의한 오픈 소스는 아닙니다.

- **무료:** 개인 학습과 취미 창작, 내 사진으로 만든 이미지를 보관하거나 개인 계정에 공유하는 것(광고, 협찬, 상품 홍보 제외), LICENSE를 함께 제공하는 비상업적 수정과 재배포.
- **개인의 상업적 이용은 허가 필요:** 의뢰받은 유료 작업, 광고·상품 홍보 콘텐츠, 소량 굿즈 판매, 유료 강의나 커뮤니티. 대체로 협의할 수 있으며 작성자의 서면 확인을 기준으로 합니다.
- **기관 이용은 계약 필수:** 회사, 스튜디오, MCN, 브랜드 등의 모든 상업적 이용(내부 이용 포함)과 앱, 웹사이트, SaaS, API로의 통합.
- **허가하지 않음:** Skill, 프롬프트, 샘플의 재판매, 이름 변경, 재포장 배포.
- Xiaoxiaodong 멤버십에는 상업 라이선스가 포함되지 않습니다. 샘플의 원본 사진은 각 촬영자에게 권리가 있으며 효과를 보여 주기 위해서만 싣습니다.

신청하려면 Xiaoxiaodong의 WeChat을 추가하고 "상업 라이선스"라고 적어 주세요. 전체 조건과 QR 코드는 [상업 라이선스 안내](COMMERCIAL.md)(중국어·영어)에 있습니다.
