# -*- coding: utf-8 -*-
"""
MANMIN 구조·토목 계산서 통합 포털 — index.html 생성기
  · 도구·근거 데이터는 아래 TOOLS / LAWS 한 곳에서만 관리한다.
  · 원칙(2026-10-29 MIN 승인): 포털에는 근거 조문·시행일만 싣고, 수치 기준은 각 계산서에 둔다.
  · 근거 확인: LawMCP(국가법령정보) 2026-10-30 조회 — 법령 현행 시행일 · 조문 제목. KDS 명칭은 각 계산서 표기(국가건설기준센터 현행본 확인).
사용: python build_portal.py  →  ../index.html
"""
import html, os, datetime

VER = "1.0.33"   # 1.0.33 (2026-12-28) 카드 판 51 옹벽 6.1.19(보강토 · 돌(블록)쌓기 탭) · 59 가설흙막이 6.1.2 · 51 설명 · 근거 칩 · 근거표 KDS 11 80 10 · 11 80 25 · 건축법 시행규칙 제25조 · 별표 6(§25-6-263) / 이전: 1.0.32 (2026-12-27) 근거표 건축법 · 시행령 행의 법률 · 대통령령 번호 삭제(시행일 · 대조일만, MANMIN 공통지침) · 매뉴얼 Ver-1.3(§25-6-257) / 이전: 1.0.31 (2026-12-27) 토목 59 가설흙막이 등재 — 계산서 6종 · 근거 9행(건축법 시행규칙 제26조 · 건설기술 진흥법 제48조 · 시행령 제101조의2 · KDS/KCS 21 30 00) · 생성 때 MM-FONT · MM-FONT-PRINT · MM-INSTALL 구간 보존 · 바닥글 「무단 복제 · 재배포 금지」(§25-6-256) / 1.0.25 1.0.25 (2026-11-27) 휴대폰(640px 이하) 근거 표 카드형 — 법령별 카드 · 조문 칩 · 적용 도구 번호 링크 배지(44px), 641px 이상 표 그대로 · 글자 불변 · MIN 「F1~F3 모두 승인」 / 1.0.24 (2026-11-25) 헤더 고정 — 분류 탭 줄 sticky(태블릿 · 데스크톱만, 휴대폰 고정 없음 · 공통 원본 MM-HEADER v1.0 · 67.개발자료[헤더고정]) · 생성 때 MM-HEADER 구간 보존 / 1.0.23 (2026-11-25) 카드 판 52 지내력 6.1.0(Ver 6.1) · 46 설계하중 6.1.4 · 근거표 대조 2026-11-25 · 제48조의2 · 제60조 내진등급 병기 · 제4조 제목 · KDS 11 50 05 정식 명칭 · 요약칸 자동(건축 4차 교차검증 반영, §25-6-112) / 1.0.22 (2026-11-24) 카드 판 50 토목배관 6.1.4(건축 3차 교차검증 반영 · 매뉴얼 Ver-6.1, §25-6-111) / 1.0.21 (2026-11-23) 카드 판 51 옹벽 6.1.4(교차검증 반영 · §25-6-100) / 1.0.20 (2026-11-12) 카드 판 4종 한 단계씩(html2canvas SRI, 정밀검토 B8 · §25-6-87) / 1.0.19 (2026-11-12) 카드 판 4종 한 단계씩 · 포털 자체 Pretendard SRI(CDN 판 통일 · SRI, 정밀검토 C2 · §25-6-82) / 1.0.18 (2026-11-12) 카드 판 45 · 46 · 50 · 51 한 단계씩(건물개요 원본 v1.3, 정밀검토 C10 · C4 · §25-6-80) / 1.0.17 (2026-11-12) 카드 판 50 · 51 → 6.1(화면 확대 허용 · 입력값 경고 표시, 정밀검토 B17 · B10 · §25-6-78 · 79) / 1.0.16 (2026-11-11) 카드 판 46 설계하중 → 6.1(설하중 개정 예고 메모 · S6 안내) / 1.0.15 (2026-11-11) 카드 판 45 → 6.1(개정 메모 · 판 6.1, §25-6-68) · 근거표 건축법 · 시행령 2026-11-12 시행본 / 1.0.14 (2026-11-10) 사용자 매뉴얼 Ver-1.1(계산서 5종 · 지내력 포함 · 화면 재촬영) — 화면 변경 없음 / 1.0.13 (2026-11-10) 지내력 52 판 1.1.0(보고서 PDF 불러오기 · 공별 지하수위 · 매뉴얼 Ver-1.1) / 1.0.12 (2026-11-09) 토목 52 N값 지내력 환산 등재 — 구조 2 · 토목 3 · KDS 41 19 00 · 11 50 05 근거 행 / 1.0.10 (2026-10-31) 생성기 동기화 — 24장 · 25-6 수정을 템플릿에 반영(출력 = 배포 index.html) / 종전 1.0.0 (2026-10-30) 신설 — 구조 2 · 토목 2 · 근거 법령 · 설계기준 · 앱 설치 단추 · 사용자 매뉴얼
CHECKED = "2026-11-25"          # 근거 조문 대조일
BASE = "https://manminkim-eng.github.io"

GROUPS = [
    ("struct", "구조", "내진설계 대상 · 설계하중"),
    ("civil",  "토목", "단지 우수·오수 배관 · 옹벽 · 지내력 · 가설흙막이"),
]

# no, group, name, en, repo, ver, accent, desc(정성 서술 — 수치 기재 금지), basis(근거 칩)
TOOLS = [
    ("45", "struct", "내진설계 의무대상 판정", "Seismic Evaluation", "Seismic-Evaluation", "6.1.15", "#a78bfa",
     "허가 신청일 시점의 법령 연혁에 따라 구조 안전 · 내진설계 확인 대상과 내진등급을 판별합니다.",
     ["건축법 제48조 · 제48조의2", "시행령 제32조", "구조기준 규칙 제56조 · 별표 11 · 12", "KDS 41 17 00"]),
    ("46", "struct", "건축물 설계하중", "Design Load", "architectural-structure", "6.1.17", "#a78bfa",
     "고정 · 활 · 적설 · 풍 · 지진하중과 강도설계법 하중조합을 산정합니다.",
     ["KDS 41 12 00", "KDS 41 17 00", "KDS 17 10 00"]),
    ("50", "civil", "단지 우수 · 오수 배관", "Site Drainage Piping", "civil-engineering-piping", "6.1.19", "#2dd4bf",
     "합리식 우수량과 계획 오수량으로 관경을 정하고 Manning 공식으로 유속을 검토합니다.",
     ["KDS 61 40 00", "KDS 61 10 00"]),
    ("51", "civil", "옹벽 안전성 검토", "Retaining Wall", "tomog-ongbyeog", "6.1.20", "#2dd4bf",
     "콘크리트 · 앵커 · 보강토 · 돌(블록)쌓기 옹벽의 활동 · 전도 · 지지력과 앵커 · 보강재를 검토합니다.",
     ["KDS 11 80 05", "KDS 11 60 00", "KDS 11 80 10 · 11 80 25", "건축법 시행규칙 제25조 · 별표 6", "KDS 11 70 05", "시설물안전법 시행령 별표 1 제8호"]),
    ("52", "civil", "N값 지내력 환산", "Soil Bearing Capacity", "Soil-Bearing-Capacity", "6.1.18", "#2dd4bf",
     "표준관입시험 N값을 보정 · 환산해 얕은기초의 허용지지력(지내력)을 추정하고, 입증자료가 없을 때의 추정 지지력 상한과 대조합니다.",
     ["KDS 41 19 00 4.2.2 · 표 4.2-1", "KDS 11 50 05", "KDS 11 30 05"]),
    ("59", "civil", "가설흙막이 구조계산서", "Temporary Earth Retaining", "Temporary-Earth-Retaining", "6.1.3", "#2dd4bf",
     "엄지말뚝과 흙막이 판, 버팀보 · 지반앵커 지지의 토압 · 근입 · 부재 · 히빙 · 보일링을 검토하고 A4 구조계산서를 만듭니다.",
     ["KDS 21 30 00", "KCS 21 30 00", "건축법 시행규칙 제26조 · 별표 7", "건설기술 진흥법 시행령 제101조의2"]),
]

# 이름, 구분, 현행(번호 · 시행일), 관련 조문, 적용 도구 번호
LAWS = [
    ("건축법", "법률",
     "2026-11-12 시행(2026-11-25 대조)", "제48조(구조내력 등) · 제48조의2(건축물 내진등급의 설정)", "45 · 46"),
    ("건축법 시행령", "대통령령",
     "2026-11-12 시행(2026-11-25 대조 · 제32조 변동 없음)", "제32조(구조 안전의 확인)", "45"),
    ("건축물의 구조기준 등에 관한 규칙", "국토교통부령",
     "2024-12-17 시행", "제56조(적용범위) · 제58조(구조안전확인서 제출) · 별표 11(중요도 및 중요도계수) · 제60조(건축물의 내진등급기준) · 별표 12(건축물의 내진등급기준)", "45 · 46"),
    ("시설물의 안전 및 유지관리에 관한 특별법 시행령", "대통령령",
     "2026-09-15 시행", "제4조(시설물의 종류) · 별표 1(제1종시설물 및 제2종시설물의 종류) 제8호 옹벽 및 절토사면", "51"),
    ("KDS 41 건축구조기준", "국가건설기준(KCSC)",
     "국가건설기준센터 현행본", "41 12 00 건축물 설계하중 · 41 17 00 건축물 내진설계기준 · 41 19 00 건축물 기초구조 설계기준", "45 · 46 · 52"),
    ("KDS 17 · 61 · 11 설계기준", "국가건설기준(KCSC)",
     "국가건설기준센터 현행본", "17 10 00 내진설계 일반 · 61 10 00 하수도설계 일반사항 · 61 40 00 관로시설 설계기준 · 11 80 05 콘크리트옹벽 · 11 80 10 보강토옹벽 · 11 80 25 돌(블록)쌓기옹벽 · 11 60 00 앵커 설계기준 · 11 70 05 쌓기·깎기 · 11 50 05 얕은기초 설계기준(일반설계법) · 11 30 05 연약지반 설계 일반", "46 · 50 · 51 · 52"),
    ("건축법 시행규칙", "국토교통부령",
     "2026-02-27 시행(2026-12-28 대조)", "제25조(대지의 조성) · 별표 6(옹벽에 관한 기술적 기준) · 제26조(토지의 굴착부분에 대한 조치) 제1항제3호 · 별표 7(토질에 따른 경사도)", "51 · 59"),
    ("건설기술 진흥법", "법률",
     "2025-10-01 시행(2026-12-27 대조)", "제48조(설계도서의 작성 등) 제5항", "59"),
    ("건설기술 진흥법 시행령", "대통령령",
     "2026-06-09 시행(2026-12-27 대조)", "제101조의2(가설구조물의 구조적 안전성 확인) 제1항제3호", "59"),
    ("KDS · KCS 21 가설공사", "국가건설기준(KCSC)",
     "국가건설기준센터 현행본(2024 · 2026-12-27 대조)", "KDS 21 30 00 가설흙막이 설계기준 · KCS 21 30 00 가설흙막이 공사", "59"),
]

e = html.escape
import re
def nw(t):  # 날짜 · 고시 번호는 줄바꿈 금지
    return re.sub(r"(\d{4}-\d{2}-\d{2}|제\d{4}-\d+호)", r'<span class="nw">\1</span>', t)

def card(t):
    no, g, name, en, repo, ver, acc, desc, basis = t
    ver = ".".join(ver.split(".")[:2])   # 카드 판은 앞 두 자리(작업지시서 §25-6-19)
    chips = "".join(f'<span class="chip">{e(b)}</span>' for b in basis)
    return f'''
    <a class="tcard" data-g="{g}" href="../{repo}/" style="--acc:{acc}" aria-label="{e(name)} 계산서 열기">
      <div class="tc-top"><span class="tc-dot" aria-hidden="true"></span><span class="tc-no">{"S" if t[1]=="struct" else "C"} · {no}</span><span class="tc-ver">Ver {ver}</span></div>
      <h3 class="tc-name">{e(name)}</h3>
      <div class="tc-en">{e(en)}</div>
      <p class="tc-desc">{e(desc)}</p>
      <div class="tc-chips" aria-label="근거 기준">{chips}</div>
      <div class="tc-foot">
        <span class="tc-man" role="link" tabindex="0" data-href="../{repo}/manual/">사용자 매뉴얼</span>
        <span class="tc-go">계산서 열기 <span class="arw" aria-hidden="true">→</span></span>
      </div>
    </a>'''

def group(gid, gname, gsub):
    items = [t for t in TOOLS if t[1] == gid]
    return f'''
  <section class="grp" id="g-{gid}" data-g="{gid}">
    <div class="grp-hd"><span class="grp-tag">{e(gname)}</span><span class="grp-sub">{e(gsub)}</span><span class="grp-n">{len(items)} tools</span></div>
    <div class="grid">{"".join(card(t) for t in items)}
    </div>
  </section>'''

# 2026-11-27 모바일 표시 — 조문은 « · » 단위 칩, 적용 도구 번호는 도구 링크(글자 · 순서는 LAWS 그대로, 화면 641px 이상은 표 모양 그대로)
def _split_arts(a):
    out, buf, depth, i, dash = [], "", 0, 0, False   # dash: 괄호 밖 « — » 붙임 설명이 이 칩에 시작됨
    while i < len(a):
        c = a[i]
        if c in "(（": depth += 1
        elif c in ")）": depth = max(0, depth - 1)
        if depth == 0 and a.startswith(" — ", i): dash = True
        if depth == 0 and a.startswith(" · ", i):
            rest = a[i + 3:]
            keep = (re.match(r"제\d+[항호]", rest)                                   # 「제25조제8항 · 제9항」
                    or (re.match(r"\d+(의\d+)?(\s|$|\()", rest) and not re.match(r"\d\d \d\d \d\d", rest))   # 「별표 1 · 3 · 5」(KDS 코드는 나눔)
                    or (dash and not buf.endswith("대조")))                      # 「— 제16조 · 제26조 … 대조」 붙임 설명
            if not keep:
                out.append(buf); buf = ""; dash = False; i += 3; continue
        buf += c; i += 1
    out.append(buf)
    return out
def arts(a):
    return '<span class="sep"> · </span>'.join(f'<span class="art">{e(x)}</span>' for x in _split_arts(a))
_REPO = {t[0]: t[4] for t in TOOLS}
def tools(t):
    nums = [x.strip() for x in t.split("·")]
    return '<span class="sep"> · </span>'.join(f'<a class="tno" href="../{_REPO[x]}/" aria-label="{x}번 계산서 열기">{x}</a>' if x in _REPO else e(x) for x in nums)

law_rows = "".join(f'''
        <tr><th scope="row">{e(n)}</th><td class="kind">{e(k)}</td><td class="cur">{nw(e(d))}</td><td class="arts">{arts(a)}</td><td class="num tools">{tools(t)}</td></tr>''' for n, k, d, a, t in LAWS)

tabs = f'<button class="tab on" data-tab="all" role="tab" aria-selected="true">전체 <span class="tn">{len(TOOLS)}</span></button>' + "".join(
    f'<button class="tab" data-tab="{g}" role="tab" aria-selected="false">{e(n)} <span class="tn">{sum(1 for t in TOOLS if t[1]==g)}</span></button>' for g, n, _ in GROUPS)

VER2 = ".".join(VER.split(".")[:2])   # 화면 하단 판은 두 자리
page = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ENGINEER KIM MANMIN · 구조·토목 계산서 통합 포털</title>
<!-- 링크 미리보기(네이버 · 카카오 · SNS) — 2026-10-30 전수 정비 -->
<link rel="canonical" href="https://manminkim-eng.github.io/struct-civil-portal/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MANMIN ENGINEERING">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="ENGINEER KIM MANMIN · 구조·토목 계산서 통합 포털">
<meta property="og:description" content="구조·토목 계산서 통합 포털 — 구조 · 토목 {len(TOOLS)}종 계산서와 근거 법령·설계기준 안내 | Engineer Kim Manmin">
<meta property="og:url" content="https://manminkim-eng.github.io/struct-civil-portal/">
<meta property="og:image" content="https://manminkim-eng.github.io/struct-civil-portal/og-card.jpg">
<meta property="og:image:secure_url" content="https://manminkim-eng.github.io/struct-civil-portal/og-card.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ENGINEER KIM MANMIN · 구조·토목 계산서 통합 포털">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="ENGINEER KIM MANMIN · 구조·토목 계산서 통합 포털">
<meta name="twitter:description" content="구조·토목 계산서 통합 포털 — 구조 · 토목 {len(TOOLS)}종 계산서와 근거 법령·설계기준 안내 | Engineer Kim Manmin">
<meta name="twitter:image" content="https://manminkim-eng.github.io/struct-civil-portal/og-card.jpg">
<meta name="description" content="구조·토목 계산서 통합 포털 — 구조 · 토목 {len(TOOLS)}종 계산서와 근거 법령·설계기준 안내 | Engineer Kim Manmin">
<meta name="theme-color" content="#120f1f">
<meta name="color-scheme" content="dark">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="구조토목">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css" integrity="sha384-ei/b2Mz3F5J8nqTvpKS89CkzDCuD7Cc+/F+OsaPUKItzHgLNKnGq3rjtYq/B7RnO" crossorigin="anonymous">
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="./assets/fonts/manmin-fonts.css"><!-- 로컬 폴백 폰트 -->
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{
  /* MANMIN 4개 통합포털 공통 글자 크기 (2026-10-30 절충안 · 소방 규격 기반) */
  --fs-badge:10.5px;--fs-cap:11.5px;--fs-sm:12.5px;--fs-desc:13px;--fs-body:14px;
  --fs-sec:16px;--fs-card:17px;--fs-stat:20px;--fs-title:clamp(16px,2.4vw,22px);--fs-brand:clamp(22px,4vw,42px);
  --bg:#0b1220;--bg-card:#121c30;--bg-deep:#080d18;
  --line:#1e2e50;--line2:#2a4070;
  --t-high:#f2f5ff;--t-body:#c2d0ec;--t-sub:#8aa2c8;
  --mech:#a78bfa;--mech-lt:#c4b5fd;--gold:#d8ac50;--gold-lt:#f1cd7c;
  --f-kr:'Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans KR','Noto Sans KR Local',sans-serif;
  --f-mono:'JetBrains Mono','Pretendard Variable',Pretendard,'Noto Sans KR','Noto Sans KR Local',Consolas,monospace;
  --radius:12px;--shadow:0 4px 20px rgba(0,0,0,.35);
}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
body{{font-family:var(--f-kr);background:var(--bg);color:var(--t-body);line-height:1.7;-webkit-font-smoothing:antialiased;overflow-x:hidden;min-height:100vh}}
.bg{{position:fixed;inset:0;z-index:0;pointer-events:none;
  background-image:linear-gradient(rgba(167,139,250,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(167,139,250,.035) 1px,transparent 1px),
  radial-gradient(ellipse 90% 50% at 50% -10%,rgba(76,56,140,.32),transparent 65%);background-size:40px 40px,40px 40px,100% 100%}}
.wrap{{position:relative;z-index:1;max-width:1120px;margin:0 auto;padding:0 24px 80px}}
a{{color:inherit}}
:focus-visible{{outline:2px solid var(--gold);outline-offset:3px}}

/* HEADER */
.hd{{padding:52px 0 8px;text-align:center}}
.pill{{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border:1px solid var(--line2);border-radius:999px;font-size:var(--fs-cap);color:var(--mech-lt);background:rgba(167,139,250,.06);font-weight:600}}
.pill i{{width:7px;height:7px;border-radius:50%;background:#4ade80;box-shadow:0 0 0 3px rgba(74,222,128,.18)}}
.brand{{display:flex;align-items:center;justify-content:center;gap:18px;margin:22px 0 14px;flex-wrap:wrap}}
.brand img{{width:72px;height:72px;border-radius:14px;border:1px solid var(--line2)}}
.brand-t{{text-align:left}}
.brand-e{{font-family:var(--f-kr);font-size:var(--fs-cap);letter-spacing:.3em;color:var(--mech-lt);text-transform:uppercase;font-weight:600}}
.brand-n{{font-family:'Orbitron',sans-serif;font-weight:900;font-size:var(--fs-brand);letter-spacing:.06em;color:var(--t-high);line-height:1.1}}
.ttl{{font-size:var(--fs-title);font-weight:700;letter-spacing:-.03em;color:var(--t-high);line-height:1.25}}
.ttl b{{color:var(--mech-lt);font-weight:900}}
.lead{{margin:12px auto 0;max-width:640px;font-size:var(--fs-body);color:var(--t-body)}}
.hline{{width:120px;height:2px;margin:26px auto 0;background:linear-gradient(90deg,transparent,var(--mech),transparent)}}

/* STATS */
.stats{{display:grid;grid-template-columns:repeat(5,1fr);gap:1px;margin:30px 0 26px;background:var(--line);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden}}
.st{{background:var(--bg-card);padding:16px 12px;text-align:center}}
.st-n{{font-family:'Orbitron',sans-serif;font-weight:900;font-size:var(--fs-stat);color:var(--t-high)}}
.st-l{{font-size:var(--fs-cap);color:var(--t-sub)}}

/* TABS */
.tabs{{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-bottom:30px}}
.tab{{font:600 var(--fs-body) var(--f-kr);color:var(--t-sub);background:var(--bg-card);border:1px solid var(--line2);border-radius:999px;min-height:44px;padding:0 18px;cursor:pointer;display:inline-flex;align-items:center;gap:8px;transition:.2s}}
.tab:hover{{color:var(--t-high);border-color:var(--mech)}}
.tab.on{{color:#0b1220;background:var(--mech-lt);border-color:var(--mech-lt);font-weight:700}}
.tn{{font-family:var(--f-mono);font-size:var(--fs-cap);opacity:.8}}
.tab-law{{text-decoration:none}}
.tab-man{{border-color:#9cc3f5;color:#c8dcf8}}.tab-man:hover{{border-color:#c8dcf8;color:var(--t-high)}}

/* GROUP */
.grp{{margin-bottom:40px}}
.grp-hd{{display:flex;align-items:center;gap:12px;margin-bottom:16px;flex-wrap:wrap}}
.grp-tag{{font-weight:800;color:var(--t-high);font-size:var(--fs-sec);padding-left:12px;border-left:3px solid var(--mech)}}
/* 2026-10-31 §25-6 4단계 — 카드 · 묶음 막대 색 공종별 분리: 구조 보라 #a78bfa · 토목 청록 #2dd4bf (포털 자체 색은 보라 유지) */
#g-struct .grp-tag{{border-left-color:#a78bfa}}#g-civil .grp-tag{{border-left-color:#2dd4bf}}
.grp-sub{{font-size:var(--fs-sm);color:var(--t-sub)}}
.grp-n{{margin-left:auto;font-family:var(--f-mono);font-size:var(--fs-cap);color:var(--t-sub)}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}

/* CARD */
.tcard{{position:relative;display:flex;flex-direction:column;background:var(--bg-card);border:1px solid var(--line);border-radius:var(--radius);padding:22px 22px 18px;text-decoration:none;box-shadow:var(--shadow);transition:transform .22s,border-color .22s,box-shadow .22s;overflow:hidden}}
.tcard::before{{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,var(--acc),transparent);opacity:.85}}
.tcard:hover{{transform:translateY(-4px);border-color:var(--acc);box-shadow:0 12px 32px rgba(0,0,0,.45)}}
.tc-top{{display:flex;align-items:center;gap:8px;margin-bottom:12px}}
.tc-dot{{width:9px;height:9px;border-radius:50%;background:var(--acc)}}
.tc-no{{font-family:var(--f-mono);font-size:var(--fs-badge);letter-spacing:.08em;color:var(--t-sub)}}
.tc-ver{{margin-left:auto;font-family:var(--f-mono);font-size:var(--fs-badge);color:var(--t-sub);border:1px solid var(--line2);border-radius:6px;padding:1px 7px}}
.tc-name{{font-size:var(--fs-card);font-weight:800;letter-spacing:-.01em;color:var(--t-high);line-height:1.35}}
.tc-en{{font-family:var(--f-mono);font-size:var(--fs-cap);letter-spacing:.06em;color:var(--t-sub);text-transform:uppercase;margin-top:2px}}
.tc-desc{{margin:12px 0 14px;font-size:var(--fs-desc);line-height:1.75;flex:1}}
.tc-chips{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px}}
.chip{{font-size:var(--fs-cap);color:var(--t-body);background:var(--bg-deep);border:1px solid var(--line2);border-radius:6px;padding:3px 8px}}
.tc-foot{{display:flex;align-items:center;gap:10px;border-top:1px solid var(--line);padding-top:12px}}
.tc-man{{font-size:var(--fs-cap);color:var(--mech-lt);min-height:44px;display:inline-flex;align-items:center;cursor:pointer;text-decoration:underline;text-underline-offset:3px}}
.tc-man:hover{{color:var(--gold-lt)}}
.tc-go{{margin-left:auto;font-size:var(--fs-body);font-weight:700;color:var(--t-high)}}
.arw{{display:inline-block;transition:transform .22s}}
.tcard:hover .arw{{transform:translateX(4px)}}
.grp.off{{display:none}}

/* LAW */
.law{{margin-top:12px;scroll-margin-top:20px}}
.law-hd{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:12px}}
.law-hd h2{{font-size:var(--fs-sec);font-weight:800;color:var(--t-high);letter-spacing:-.02em}}
.law-hd span{{font-size:var(--fs-sm);color:var(--t-sub)}}
.tbl-wrap{{overflow-x:auto;border:1px solid var(--line);border-radius:var(--radius);background:var(--bg-card)}}
table{{width:100%;border-collapse:collapse;font-size:var(--fs-sm);min-width:760px}}
th,td{{padding:12px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
thead th{{background:var(--bg-deep);color:var(--t-sub);font-weight:500;font-size:var(--fs-cap);white-space:nowrap}}
tbody th{{color:var(--t-high);font-weight:700}}
tbody tr:last-child th,tbody tr:last-child td{{border-bottom:0}}
td.num{{font-family:var(--f-mono);font-size:var(--fs-sm);white-space:nowrap}}
td.cur{{font-family:var(--f-mono);font-size:var(--fs-sm);min-width:150px;word-break:keep-all}}
.nw{{white-space:nowrap}}
td.kind{{white-space:nowrap;font-size:var(--fs-sm);color:var(--t-sub)}}
tbody th{{min-width:170px}}
.note{{margin-top:14px;padding:14px 16px;border:1px solid var(--line2);border-left:3px solid var(--gold);border-radius:var(--radius);background:rgba(216,172,80,.05);font-size:var(--fs-sm)}}
.note b{{color:var(--gold-lt)}}
.note a{{color:var(--mech-lt)}}
.law a.tno{{color:inherit;text-decoration:none}}
.law a.tno:hover{{color:var(--pa-lt);text-decoration:underline}}
/* 2026-11-27 휴대폰(640px 이하) — 근거 표를 법령별 카드로(글자 그대로, 표시만) */
@media (max-width:640px){{
  .law .tbl-wrap{{overflow:visible;border:0;background:transparent}}
  .law table{{min-width:0;display:block}}
  .law thead{{display:none}}
  .law tbody{{display:grid;gap:10px}}
  .law tbody tr{{display:block;background:var(--bg-card);border:1px solid var(--line);border-left:3px solid var(--pa);border-radius:var(--radius);padding:14px 14px 12px}}
  .law tbody th,.law tbody td{{display:block;padding:0;border:0;min-width:0;white-space:normal}}
  .law tbody th{{font-size:var(--fs-body);line-height:1.45;word-break:keep-all;margin-bottom:6px}}
  .law tbody td:nth-of-type(1){{display:inline-block;font-family:var(--f-kr);font-size:var(--fs-cap);color:var(--pa-lt);border:1px solid var(--line2);border-radius:6px;padding:1px 7px;margin:0 6px 6px 0}}
  .law tbody td:nth-of-type(2){{display:inline;font-family:var(--f-kr);font-size:var(--fs-cap);color:var(--t-sub);word-break:keep-all}}
  .law tbody td:nth-of-type(2) .nw{{font-family:var(--f-mono)}}
  .law td.arts{{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;font-size:var(--fs-sm);line-height:1.55}}
  .law td.arts .sep,.law td.tools .sep{{display:none}}
  .law td.arts .art{{background:var(--bg-deep);border:1px solid var(--line2);border-radius:6px;padding:3px 8px;word-break:keep-all}}
  .law td.tools{{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:10px;padding-top:10px;border-top:1px dashed var(--line)}}
  .law td.tools::before{{content:"적용 도구";font:600 var(--fs-cap) var(--f-kr);color:var(--t-sub);margin-right:4px}}
  .law a.tno{{font:700 var(--fs-sm) var(--f-mono);min-width:44px;min-height:44px;display:inline-flex;align-items:center;justify-content:center;border-radius:8px;color:var(--pa-lt);background:rgba(var(--pa-rgb),.12);border:1px solid rgba(var(--pa-rgb),.35)}}
}}

/* FOOTER */
.ft{{margin-top:48px;padding-top:22px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:var(--fs-sm);color:var(--t-sub)}}
.ft a{{color:var(--mech-lt)}}
.ft .mono{{font-family:var(--f-mono)}}

/* 앱 설치 */
.tab-inst{{font-weight:700}}
.tab-inst svg{{width:15px;height:15px;flex-shrink:0}}
.pwa-bar{{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:40;width:min(560px,calc(100% - 32px));display:flex;align-items:center;gap:12px;
  padding:12px 14px;background:var(--bg-card);border:1px solid var(--line2);border-left:3px solid var(--gold);border-radius:var(--radius);box-shadow:0 12px 32px rgba(0,0,0,.5)}}
.pwa-bar img{{width:40px;height:40px;border-radius:8px;flex-shrink:0}}
.pwa-bar-t{{flex:1;min-width:0;font-size:var(--fs-cap);line-height:1.5}}
.pwa-bar-t b{{display:block;color:var(--t-high);font-size:var(--fs-body)}}
.pwa-bar button,.ios-x,.ios-ok{{font:600 var(--fs-sm) var(--f-kr);min-height:44px;padding:0 14px;border-radius:8px;cursor:pointer}}
.pwa-yes,.ios-ok{{background:var(--gold);color:#0b1220;border:0}}
.pwa-yes:hover,.ios-ok:hover{{background:var(--gold-lt)}}
.pwa-no,.ios-x{{background:transparent;color:var(--t-sub);border:1px solid var(--line2)}}
.pwa-no:hover,.ios-x:hover{{color:var(--t-high);border-color:var(--mech)}}
.ios-guide{{position:fixed;inset:0;z-index:50;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(5,9,18,.72)}}
.ios-box{{width:min(440px,100%);background:var(--bg-card);border:1px solid var(--line2);border-radius:var(--radius);box-shadow:0 16px 48px rgba(0,0,0,.6);padding:22px 22px 18px}}
.ios-box h2{{font-size:var(--fs-body);font-weight:800;color:var(--t-high);margin-bottom:12px}}
.ios-box ol{{list-style:none;counter-reset:s;display:grid;gap:10px;margin-bottom:12px}}
.ios-box li{{counter-increment:s;display:flex;gap:10px;align-items:flex-start;font-size:var(--fs-desc)}}
.ios-box li::before{{content:counter(s);flex-shrink:0;width:24px;height:24px;border-radius:50%;background:var(--mech);color:#0b1220;font:700 var(--fs-cap) var(--f-mono);display:flex;align-items:center;justify-content:center;margin-top:1px}}
.ios-box li svg{{width:16px;height:16px;vertical-align:-3px;color:var(--mech-lt)}}
.ios-note{{font-size:var(--fs-sm);color:var(--t-sub);border-top:1px solid var(--line);padding-top:10px;margin-bottom:14px}}
.ios-act{{display:flex;gap:8px;justify-content:flex-end}}
[hidden]{{display:none!important}}

/* 5단계 반응형 */
@media (max-width:1240px){{.wrap{{max-width:100%}}}}
@media (max-width:1024px){{.grid{{grid-template-columns:repeat(2,1fr)}}}}
@media (max-width:760px){{.stats{{grid-template-columns:repeat(3,1fr)}}.st:nth-child(n+4){{grid-column:span 1}}}}
@media (max-width:640px){{
  .wrap{{padding:0 16px 64px}}.hd{{padding-top:36px}}
  .grid{{grid-template-columns:1fr}}
  .stats{{grid-template-columns:repeat(2,1fr)}}.st:last-child{{grid-column:1/-1}}
  .brand img{{width:56px;height:56px}}
  .tab{{min-height:48px}}.tc-man{{min-height:48px}}
  .grp-n{{margin-left:0;width:100%}}
  .ft a{{display:inline-flex;align-items:center;min-height:48px}}
  .pwa-bar{{bottom:12px;flex-wrap:wrap}}.pwa-bar img{{display:none}}.pwa-bar-t{{flex-basis:100%}}
  .pwa-bar button,.ios-x,.ios-ok{{min-height:48px;flex:1}}
}}
@media (max-width:480px){{.brand-e{{letter-spacing:.2em}}.tabs{{justify-content:flex-start}}}}
@media (max-width:400px){{.tcard{{padding:18px 16px 14px}}}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important;scroll-behavior:auto!important}}}}
@media print{{.bg,.tabs,.pwa-bar,.ios-guide{{display:none!important}}body{{background:#fff;color:#111}}.tcard,.tbl-wrap,.st{{background:#fff;box-shadow:none;break-inside:avoid}}
  .tc-name,.ttl,.law-hd h2,tbody th,.st-n,.brand-n{{color:#111}}.grp.off{{display:block}}}}

/* 모바일 최소 11px 하한 (2026-10-30 · 4개 포털 공통) */
@media (max-width:640px){{:root{{--fs-badge:11px}}}}

/* ══ 4개 통합포털 헤더·버튼 통일 (2026-10-30) — 구조·치수는 공통, 색상만 포털별 ══ */
:root{{--pa:#a78bfa;--pa-lt:#c4b5fd;--pa-deep:#4c388c;--pa-rgb:167,139,250;--bg:#0e0b1a;--bg-card:#171328;--bg-deep:#090712;--line:#2c2550;--line2:#3f3570;--t-body:#cfc8ec;--t-sub:#9d93c8;}}
.hd{{padding:52px 0 0}}
.pill{{gap:7px;padding:5px 16px 5px 12px;border:1px solid rgba(var(--pa-rgb),.28);background:rgba(var(--pa-rgb),.08);color:var(--pa-lt);letter-spacing:.1em;text-transform:uppercase;margin-bottom:16px;line-height:1.4}}
.pill i{{background:var(--pa);box-shadow:none;animation:mmPulse 2.2s ease infinite}}
@keyframes mmPulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.brand{{gap:20px;margin:0 0 20px}}
.brand img{{width:80px;height:80px;border-radius:16px;object-fit:cover;border:1px solid rgba(var(--pa-rgb),.2);box-shadow:0 4px 24px rgba(0,0,0,.5),0 0 0 1px rgba(var(--pa-rgb),.08)}}
.brand-e{{color:var(--pa);letter-spacing:.16em;margin-bottom:4px;line-height:1.4}}
.brand-n{{letter-spacing:.06em;line-height:1;background:linear-gradient(140deg,var(--pa-lt) 0%,var(--pa) 40%,var(--pa-deep) 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent}}
.ttl{{color:var(--t-body);letter-spacing:.02em;line-height:1.25;margin-bottom:8px}}
.ttl b{{color:var(--pa);font-weight:700}}
.lead{{margin:0 auto 36px;max-width:560px;line-height:1.85;color:var(--t-sub)}}
.hline{{width:auto;height:1px;margin:0 0 40px;background:linear-gradient(90deg,transparent,rgba(var(--pa-rgb),.35),transparent)}}
.stats{{gap:10px;margin:0 0 44px;background:none;border:0;border-radius:0;overflow:visible}}
.st{{border:1px solid var(--line);border-radius:12px;padding:14px 8px}}
.st-n{{color:var(--pa);line-height:1;margin-bottom:6px}}
.st-l{{font-weight:600;line-height:1.4}}
.tabs{{gap:6px;margin-bottom:32px}}
.tab{{background:transparent;border:1px solid rgba(var(--pa-rgb),.35);color:var(--t-sub);padding:0 22px;gap:6px;letter-spacing:.02em}}
.tab:hover{{color:var(--t-high);border-color:rgba(var(--pa-rgb),.6)}}
.tab.on{{background:var(--pa-deep);border-color:var(--pa);color:#fff;box-shadow:0 0 20px rgba(var(--pa-rgb),.4)}}
.tn{{display:inline-flex;align-items:center;justify-content:center;min-width:18px;height:18px;padding:0 5px;border-radius:100px;background:rgba(255,255,255,.18);font-family:var(--f-kr);font-weight:800;opacity:1;line-height:1}}
.tab.on .tn{{background:rgba(255,255,255,.25)}}
.tab-man{{border-color:rgba(255,255,255,.28);color:#e2e8f0}}
.tab-man:hover{{border-color:rgba(255,255,255,.5);color:#fff}}
.tcard{{border-radius:18px}}
.tc-man{{position:relative;min-height:28px;padding:0 11px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);color:#e2e8f0;font-weight:800;text-decoration:none;white-space:nowrap}}
.tc-man:hover,.tc-man:focus-visible{{background:rgba(255,255,255,.14);color:#fff}}
.tc-go{{width:32px;height:32px;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;border-radius:8px;background:rgba(255,255,255,.08);background:color-mix(in srgb,var(--acc) 14%,transparent);color:var(--acc);font-size:0}}
.tc-go .arw{{font-size:var(--fs-body);font-weight:700}}
@media (max-width:640px){{
  .brand img{{width:64px;height:64px}}
  .tab{{min-height:48px}}
  .tc-man{{min-height:28px}}
  .tc-man::after{{content:"";position:absolute;left:0;right:0;top:50%;height:44px;transform:translateY(-50%)}}
}}
@media (max-width:480px){{.brand-e{{letter-spacing:.16em}}}}
@media (prefers-reduced-motion:reduce){{.pill i{{animation:none}}}}
@media print{{.brand-n{{-webkit-text-fill-color:#111;color:#111;background:none}}.tab-man{{color:#111}}}}
</style>
</head>
<body>
<div class="bg" aria-hidden="true"></div>
<div class="wrap">

<header class="hd">
  <div class="pill"><i aria-hidden="true"></i>근거 조문 대조 {CHECKED} · 국가법령정보</div>
  <div class="brand">
    <img src="icons/icon-192.png" alt="ENGINEER KIM MANMIN 로고" width="72" height="72">
    <div class="brand-t"><div class="brand-e">Engineer</div><div class="brand-n">KIM MANMIN</div></div>
  </div>
  <h1 class="ttl">구조·토목 <b>계산서 통합 포털</b></h1>
  <p class="lead">구조 · 토목 계산서 {len(TOOLS)}종을 한곳에서 열고, 계산서마다 적용한 근거 법령과 설계기준을 확인합니다.</p>
  <div class="hline" aria-hidden="true"></div>
</header>

<div class="stats">
  <div class="st"><div class="st-n">{len(TOOLS)}</div><div class="st-l">{" · ".join(n + " " + str(sum(1 for t in TOOLS if t[1] == g)) for g, n, _ in GROUPS)}</div></div>
  <div class="st"><div class="st-n">KDS 41</div><div class="st-l">건축구조기준</div></div>
  <div class="st"><div class="st-n">KDS 61 · 11</div><div class="st-l">하수도 · 옹벽</div></div>
  <div class="st"><div class="st-n">PWA</div><div class="st-l">오프라인 지원</div></div>
  <div class="st"><div class="st-n">A4</div><div class="st-l">계산서 인쇄</div></div>
</div>

<nav class="tabs" role="tablist" aria-label="분류">
  {tabs}
  <a class="tab tab-law" href="#law">근거 법령·기준</a>
  <a class="tab tab-law tab-man" href="./manual/" target="_blank" rel="noopener" aria-label="포털 사용자 매뉴얼 (새 창)">사용자 매뉴얼</a>
  <button class="tab tab-man tab-inst" id="pwa-inst" type="button" hidden aria-label="이 포털을 앱으로 설치"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M5 21h14"/></svg>앱 설치</button>
</nav>
{"".join(group(*g) for g in GROUPS)}

<section class="law" id="law">
  <div class="law-hd"><h2>근거 법령 · 설계기준</h2><span>대조일 {CHECKED} · 국가법령정보(LawMCP) 기준</span></div>
  <div class="tbl-wrap">
    <table>
      <thead><tr><th scope="col">법령 · 기준</th><th scope="col">구분</th><th scope="col">현행</th><th scope="col">관련 조문 · 코드</th><th scope="col">적용 도구</th></tr></thead>
      <tbody>{law_rows}
      </tbody>
    </table>
  </div>
  <p class="note"><b>안내</b> — 이 포털은 계산서별 근거와 시행일만 안내합니다. 수치 기준(하중 · 계수 · 관경 · 안전율 등)은 각 계산서의 산출근거표에서 확인하십시오. 최종 구조 설계값은 구조기술사 · 토목 설계자의 검토를 받으십시오. KDS 코드 원문과 개정 이력은 <a href="https://www.kcsc.re.kr/" target="_blank" rel="noopener">국가건설기준센터</a>에서 확인하십시오.</p>
</section>

<footer class="ft">
  <span>© 2026 김만민 건축사 · (주)대성건축사사무소 · 무단 복제 · 재배포 금지 — <a href="{BASE}/KIMMANMIN/" target="_blank" rel="noopener">MANMIN 홈페이지</a></span>
  <span class="mono">STRUCT · CIVIL PORTAL · Ver {VER2}</span>
</footer>
</div>

<div class="pwa-bar" id="pwa-bar" role="region" aria-label="앱 설치 안내" hidden>
  <img src="icons/icon-96.png" alt="" width="40" height="40">
  <div class="pwa-bar-t"><b>구조·토목 포털을 앱으로 설치</b>홈 화면에서 바로 열고, 오프라인에서도 포털을 볼 수 있습니다.</div>
  <button class="pwa-no" id="pwa-no" type="button">닫기</button>
  <button class="pwa-yes" id="pwa-yes" type="button">설치</button>
</div>

<div class="ios-guide" id="ios-guide" role="dialog" aria-modal="true" aria-labelledby="ios-t" hidden>
  <div class="ios-box">
    <h2 id="ios-t">아이폰 · 아이패드에서 설치</h2>
    <ol>
      <li><span>화면 아래(아이패드는 위)의 <b>공유</b> 단추 <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3"/><path d="M7 8l5-5 5 5"/><path d="M5 12v8h14v-8"/></svg>를 누릅니다.</span></li>
      <li><span>목록에서 <b>홈 화면에 추가</b>를 고른 뒤 <b>추가</b>를 누릅니다.</span></li>
    </ol>
    <p class="ios-note">설치되는 범위는 이 포털입니다. 카드에서 연 계산서는 앱 안의 브라우저 창으로 열리며, 계산서도 앱으로 쓰려면 각 계산서 화면에서 같은 방법으로 설치합니다.</p>
    <div class="ios-act"><button class="ios-ok" id="ios-ok" type="button">확인</button></div>
  </div>
</div>

<script>
(function(){{
  var tabs=document.querySelectorAll('.tab[data-tab]'),grps=document.querySelectorAll('.grp');
  tabs.forEach(function(t){{t.addEventListener('click',function(){{
    var k=t.getAttribute('data-tab');
    tabs.forEach(function(x){{var on=x===t;x.classList.toggle('on',on);x.setAttribute('aria-selected',on?'true':'false');}});
    grps.forEach(function(g){{g.classList.toggle('off',k!=='all'&&g.getAttribute('data-g')!==k);}});
  }});}});
  function go(el,ev){{ev.preventDefault();ev.stopPropagation();window.open(el.getAttribute('data-href'),'_blank','noopener');}}
  document.querySelectorAll('.tc-man').forEach(function(m){{
    m.addEventListener('click',function(ev){{go(m,ev);}});
    m.addEventListener('keydown',function(ev){{if(ev.key==='Enter'||ev.key===' ')go(m,ev);}});
  }});
  if('serviceWorker' in navigator){{window.addEventListener('load',function(){{navigator.serviceWorker.register('./sw.js').catch(function(){{}});}});}}

  /* 앱 설치 — 지원 브라우저: beforeinstallprompt · 아이폰/아이패드: 안내 상자 · 설치된 앱 화면: 숨김 */
  var inst=document.getElementById('pwa-inst'),bar=document.getElementById('pwa-bar'),
      yes=document.getElementById('pwa-yes'),no=document.getElementById('pwa-no'),
      ios=document.getElementById('ios-guide'),iosOk=document.getElementById('ios-ok'),dp=null,last=null;
  var standalone=(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true;
  var isIOS=/iPad|iPhone|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
  function ss(k,v){{try{{if(v===undefined)return sessionStorage.getItem(k);sessionStorage.setItem(k,v);}}catch(e){{return null;}}}}
  function showBar(){{if(standalone||ss('sc-inst-bar'))return;setTimeout(function(){{if(!standalone&&(dp||isIOS))bar.hidden=false;}},2000);}}
  function hideAll(){{inst.hidden=true;bar.hidden=true;}}
  function openIOS(){{last=document.activeElement;bar.hidden=true;ios.hidden=false;iosOk.focus();}}
  function closeIOS(){{ios.hidden=true;if(last&&last.focus)last.focus();}}
  function doInstall(){{
    if(dp){{bar.hidden=true;dp.prompt();dp.userChoice.then(function(c){{if(c.outcome==='accepted')hideAll();dp=null;if(c.outcome!=='accepted')inst.hidden=true;}});}}
    else if(isIOS){{openIOS();}}
  }}
  if(!standalone){{
    window.addEventListener('beforeinstallprompt',function(e){{e.preventDefault();dp=e;inst.hidden=false;showBar();}});
    if(isIOS){{inst.hidden=false;showBar();}}
  }}
  window.addEventListener('appinstalled',function(){{dp=null;hideAll();}});
  inst.addEventListener('click',doInstall);yes.addEventListener('click',doInstall);
  no.addEventListener('click',function(){{bar.hidden=true;ss('sc-inst-bar','1');}});
  iosOk.addEventListener('click',closeIOS);
  ios.addEventListener('click',function(e){{if(e.target===ios)closeIOS();}});
  document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!ios.hidden)closeIOS();}});
}})();
</script>
</body>
</html>
'''
if __name__ == "__main__":   # 2026-10-31 — runpy.run_path(매뉴얼 생성기)로 읽힐 때는 쓰지 않음
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "index.html")
    # 2026-11-25 헤더 고정 — 67.개발자료[헤더고정] inject.py 가 넣은 MM-HEADER 구간은 다시 생성해도 그대로 둔다(구간은 inject.py 로만 고침)
    import re as _re
    _old = open(out, encoding="utf-8").read() if os.path.exists(out) else ""
    _m = _re.search(r"<!-- MM-HEADER:BEGIN v[\d.]+ -->.*?<!-- MM-HEADER:END -->", _old, _re.S)
    if _m:
        _i = page.rfind("</body>")
        if _i < 0: raise SystemExit("MM-HEADER 보존: 생성 결과에 </body> 없음 — 중단(헤더 고정 구간을 넣을 자리 없음)")
        page = page[:_i] + _m.group(0).replace("\r\n", "\n") + "\n" + page[_i:]
    # 2026-12-27 공통 구간 보존 — MM-FONT · MM-FONT-PRINT(77.개발자료[글꼴통일]) · MM-INSTALL(74.개발자료[설치공통])도 각 inject.py 가 넣은 구간을 그대로 둔다
    _f = [_re.search(r"<!-- %s:BEGIN v[\d.]+ -->.*?<!-- %s:END -->" % (k, k), _old, _re.S) for k in ("MM-FONT", "MM-FONT-PRINT")]
    if all(_f):
        _pl = _re.search(r'<link rel="stylesheet" href="https://cdn\.jsdelivr\.net/gh/orioncactus/pretendard@[^"]+"[^>]*>\n', page)
        if not _pl: raise SystemExit("MM-FONT 보존: 생성 결과에 Pretendard 링크 없음 — 중단")
        page = page[:_pl.start()] + "\n".join(x.group(0).replace("\r\n", "\n") for x in _f) + "\n" + page[_pl.end():]
    _n = _re.search(r"<!-- MM-INSTALL:BEGIN v[\d.]+ -->.*?<!-- MM-INSTALL:END -->", _old, _re.S)
    if _n:
        _i = page.find("</head>")
        if _i < 0: raise SystemExit("MM-INSTALL 보존: 생성 결과에 </head> 없음 — 중단")
        page = page[:_i] + _n.group(0).replace("\r\n", "\n") + "\n" + page[_i:]
    open(out, "w", encoding="utf-8").write(page)
    print("written", os.path.getsize(out), "bytes ·", len(TOOLS), "tools ·", len(LAWS), "laws")
