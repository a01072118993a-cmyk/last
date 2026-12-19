import math
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="ROAD TO PRO 3D", page_icon="🎯", layout="wide", initial_sidebar_state="collapsed")

st.markdown('''<style>
.stApp {background: #0b111b; color:#e9f4ff;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stMetric"] {background:#142233; padding:16px; border:1px solid #2e465a; border-radius:10px;}
.stButton > button {background:#17384b;color:white;border:1px solid #58d9f9;min-height:46px;border-radius:6px;}
h1,h2,h3 {color:#bdefff!important;}
[data-testid="stProgressBar"] > div {background-color:#39d8e9;}
</style>''', unsafe_allow_html=True)

training = components.declare_component("road_to_pro_3d", path=str(Path(__file__).parent / "training"))

for k, v in {"page":"intro", "nickname":"", "attempt":1, "history":[], "result":None}.items():
    if k not in st.session_state:
        st.session_state[k] = v


def score_int(value):
    try:
        return max(0, min(100, int(value)))
    except (ValueError, TypeError, OverflowError):
        return 0


def rank(score):
    return next(name for minimum, name in [(90,"PRO"),(80,"DIAMOND"),(65,"PLATINUM"),(50,"GOLD"),(30,"SILVER"),(0,"BRONZE")] if score >= minimum)


def save_result(result):
    if not isinstance(result, dict) or not all(k in result for k in ("aim", "reaction", "sense")):
        return False
    scores = {"에임":score_int(result["aim"]), "반응속도":score_int(result["reaction"]), "상황판단":score_int(result["sense"])}
    average = round(sum(scores.values())/3, 1)
    raw = result.get("detail", {})
    if not isinstance(raw, dict):
        raw = {}
    st.session_state.result = {"scores":scores, "average":average, "detail":raw}
    st.session_state.history.append({"도전":st.session_state.attempt, **scores, "종합 점수":average})
    st.session_state.page = "ending"
    return True


def game_reset():
    st.session_state.attempt += 1
    st.session_state.result = None
    st.session_state.page = "game"

st.caption("FPS CAREER SIMULATOR　/　ROAD TO PRO 3D")

if st.session_state.page == "intro":
    st.title("ROAD TO PRO : 3D")
    st.markdown('''### PROLOGUE — 꿈의 시작
    세계 최고의 FPS 프로게이머가 되는 것이 너의 꿈이었다.
    어느 날, 신생 프로팀 **NOVA**가 신인 선수 선발을 공고한다.
    코치는 세 가지 3D 훈련을 모두 수행하고 실력을 증명하라는 미션을 준다.

    **오늘의 도전은 프로 무대로 향하는 첫걸음이다.**''')
    st.divider()
    c1,c2,c3=st.columns(3)
    c1.markdown("**01　에임**\n\n15초 동안 훈련 드론을 명중시키기")
    c2.markdown("**02　반응속도**\n\n초록색 신호에 즉시 사격하기 (5회)")
    c3.markdown("**03　상황판단**\n\n아군과 적군 드론 구별하기 (10회)")
    st.info("훈련은 자동으로 다음 스테이지로 연결됩니다. 조작: WASD 이동 · 마우스 시점 · 좌클릭 사격 · ESC 마우스 잠금 해제. PC 브라우저 권장.")
    name=st.text_input("선수 닉네임", max_chars=24, placeholder="예: ROOKIE")
    if st.button("게임 시작 ▶", type="primary", use_container_width=True):
        if name.strip():
            st.session_state.nickname=name.strip()
            st.session_state.page="game"
            st.rerun()
        else:
            st.warning("닉네임을 입력하세요.")

elif st.session_state.page == "game":
    st.title(f"{st.session_state.nickname} 선수의 입단 도전")
    st.caption(f"도전 {st.session_state.attempt}회차 | 세 미션을 순서대로 진행합니다.")
    result=training(attempt=st.session_state.attempt, key=f"training_{st.session_state.attempt}", default=None)
    if result is not None and save_result(result):
        st.rerun()

elif st.session_state.page == "ending":
    result=st.session_state.result
    scores=result["scores"]
    total=result["average"]
    st.title("FINAL RESULT")
    st.caption(f"{st.session_state.nickname} 선수 | 도전 {st.session_state.attempt}회차")
    cols=st.columns(3)
    for col,(name,score) in zip(cols,scores.items()):
        col.metric(name,f"{score} / 100")
        col.progress(score/100)
    st.metric("종합 능력치",f"{total:.1f} / 100")
    st.subheader(f"최종 랭크 : {rank(total)}")
    if total>=90:
        st.balloons()
        st.success("NOVA 프로팀 입단 성공! — YOU ARE A PRO GAMER")
        st.markdown("코치: 훌륭한 실력이군. 이제 우리와 함께 프로 무대에 오르자!")
    else:
        st.warning(f"입단 보류 — 합격까지 {90-total:.1f}점이 남았습니다.")
        st.markdown("코치: 가능성이 충분해. 약점을 분석한 뒤 다시 도전해 봐. 실패는 성장의 과정이야.")
    detail=result["detail"]
    d1,d2,d3=st.columns(3)
    if isinstance(detail.get("hits"), int): d1.metric("에임 명중 횟수",detail["hits"])
    if isinstance(detail.get("averageMs"), (int,float)) and math.isfinite(detail["averageMs"]): d2.metric("평균 사격 반응",f'{detail["averageMs"]:.0f} ms')
    if isinstance(detail.get("correct"), int): d3.metric("상황판단 성공",f'{detail["correct"]}/10')
    if min(scores.values())<100:
        weakest=min(scores, key=scores.get)
        advice={"에임":"표적을 빠르게 쫓기보다 정확히 조준하고 사격해 보세요.","반응속도":"신호가 켜지기 전에는 기다리고 켜지는 순간 사격하세요.","상황판단":"표적의 색과 표식을 확인한 뒤 적군만 선택해 보세요."}
        st.info(f"코치의 피드백 | 우선 발전시킬 역량: {weakest}\n\n{advice[weakest]}")
    st.subheader("나의 성장 기록")
    history=st.session_state.history
    st.dataframe(history, hide_index=True, use_container_width=True)
    if len(history)>1:
        delta=round(total-history[-2]["종합 점수"],1)
        st.metric("이전 도전 대비 변화",f"{delta:+.1f}점")
        st.line_chart(history,x="도전", y=["에임","반응속도","상황판단","종합 점수"])
    st.caption("점수와 입단 기준은 게임용 기준이며 실제 프로게이머 선발 기준은 아닙니다.")
    st.button("다시 도전하기 ↻", type="primary", use_container_width=True, on_click=game_reset)
    if st.button("처음부터 시작 (기록 초기화)", use_container_width=True):
        st.session_state.clear()
        st.rerun()
