import json
from pathlib import Path
from datetime import datetime

import streamlit as st

st.set_page_config(page_title="Medical AI Governance Sandbox", layout="wide")

DATA_PATH = Path("data/synthetic/cases.json")
DEMO_VIDEO_PATH = Path("assets/demo/medical_ai_governance_demo.mp4")
EXAMPLE_REPORT_PATH = Path("reports/relatorio_20260707_104126.md")

QUESTIONS = [
    {
        "key": "q1",
        "label": "Há dado pessoal ou dado sensível envolvido?",
        "score_when_true": 2,
        "score_when_false": 0,
        "recommend_when": True,
        "recommendation": "Tratar como operação envolvendo dado pessoal/sensível; aplicar minimização, segurança e finalidade.",
    },
    {
        "key": "q2",
        "label": "O caso envolve população vulnerável ou risco de viés?",
        "score_when_true": 2,
        "score_when_false": 0,
        "recommend_when": True,
        "recommendation": "Avaliar viés algorítmico e impacto em populações vulneráveis.",
    },
    {
        "key": "q3",
        "label": "A ferramenta de IA influencia diagnóstico, prognóstico, triagem ou conduta?",
        "score_when_true": 3,
        "score_when_false": 0,
        "recommend_when": True,
        "recommendation": "Exigir supervisão médica e impedir decisão automatizada sem revisão humana.",
    },
    {
        "key": "q4",
        "label": "A decisão final permanece sob responsabilidade médica humana?",
        "score_when_true": 0,
        "score_when_false": 3,
        "recommend_when": False,
        "recommendation": "Corrigir o fluxo: a decisão clínica final deve permanecer humana.",
    },
    {
        "key": "q5",
        "label": "O paciente seria informado de forma clara sobre o uso de IA?",
        "score_when_true": 0,
        "score_when_false": 2,
        "recommend_when": False,
        "recommendation": "Avaliar necessidade de comunicação clara ao paciente sobre o uso de IA.",
    },
    {
        "key": "q6",
        "label": "Há evidência de validação da ferramenta para o contexto pretendido?",
        "score_when_true": 0,
        "score_when_false": 3,
        "recommend_when": False,
        "recommendation": "Não usar clinicamente sem validação apropriada para o contexto.",
    },
    {
        "key": "q7",
        "label": "Há registro, rastreabilidade ou justificativa documentada da decisão?",
        "score_when_true": 0,
        "score_when_false": 2,
        "recommend_when": False,
        "recommendation": "Registrar justificativa, limitações e responsabilidade pela decisão.",
    },
    {
        "key": "q8",
        "label": "Os dados usados seriam anonimizados, minimizados ou adequadamente protegidos?",
        "score_when_true": 0,
        "score_when_false": 3,
        "recommend_when": False,
        "recommendation": "Rever proteção, anonimização, minimização e segurança dos dados.",
    },
]


def reveal_next_question(current_index):
    st.session_state.visible_questions = max(
        st.session_state.visible_questions,
        min(current_index + 2, len(QUESTIONS)),
    )


def toggle_demo_video():
    st.session_state.show_demo_video = not st.session_state.show_demo_video


def toggle_example_report():
    st.session_state.show_example_report = not st.session_state.show_example_report


st.title("Medical AI Governance Sandbox")
st.caption("Protótipo didático para avaliação de governança, risco, LGPD, viés e supervisão humana em IA médica.")

if "show_demo_video" not in st.session_state:
    st.session_state.show_demo_video = False
if "show_example_report" not in st.session_state:
    st.session_state.show_example_report = False

demo_col, report_col = st.columns(2)

with demo_col:
    st.button(
        "Ocultar demonstração" if st.session_state.show_demo_video else "Ver demonstração",
        on_click=toggle_demo_video,
    )

with report_col:
    st.button(
        "Ocultar relatório exemplo" if st.session_state.show_example_report else "Ver relatório exemplo",
        on_click=toggle_example_report,
    )

if st.session_state.show_demo_video:
    if DEMO_VIDEO_PATH.exists():
        st.video(str(DEMO_VIDEO_PATH))
    else:
        st.info(f"Vídeo não encontrado em {DEMO_VIDEO_PATH}.")

if st.session_state.show_example_report:
    if EXAMPLE_REPORT_PATH.exists():
        st.markdown(EXAMPLE_REPORT_PATH.read_text(encoding="utf-8"))
    else:
        st.info(f"Relatório de exemplo não encontrado em {EXAMPLE_REPORT_PATH}.")

cases = json.loads(DATA_PATH.read_text(encoding="utf-8"))

case_names = [c["title"] for c in cases]
selected = st.selectbox("Escolha um caso sintético", case_names)
case = next(c for c in cases if c["title"] == selected)

if "visible_questions" not in st.session_state:
    st.session_state.visible_questions = 1

left_col, right_col = st.columns([2, 1])

with left_col:
    st.header(case["title"])
    st.write(case["summary"])

    with st.expander("Descrição completa"):
        st.write(case["description"])

    st.subheader("Checklist de governança")
    st.caption("Responda uma opção para revelar a próxima etapa do checklist.")

    for index, question in enumerate(QUESTIONS[: st.session_state.visible_questions]):
        st.radio(
            question["label"],
            ["Sim", "Não"],
            key=question["key"],
            index=None,
            on_change=reveal_next_question,
            args=(index,),
        )

answers = {
    question["key"]: st.session_state.get(question["key"]) == "Sim"
    for question in QUESTIONS
    if st.session_state.get(question["key"]) is not None
}
checklist_complete = len(answers) == len(QUESTIONS)

if checklist_complete:
    risk_score = sum(
        question["score_when_true"] if answers[question["key"]] else question["score_when_false"]
        for question in QUESTIONS
    )

    if risk_score >= 12:
        risk = "ALTO"
    elif risk_score >= 7:
        risk = "MODERADO"
    else:
        risk = "BAIXO"

    recommendations = [
        question["recommendation"]
        for question in QUESTIONS
        if answers[question["key"]] is question["recommend_when"]
    ]

with right_col:
    if not checklist_complete:
        st.info("Responda ao checklist para gerar a avaliação preliminar.")
    else:
        st.subheader("Resultado preliminar")
        if risk == "ALTO":
            st.error("Risco alto")
        elif risk == "MODERADO":
            st.warning("Risco moderado")
        else:
            st.success("Risco baixo")

        st.metric("Classificação de risco", risk)
        st.write(f"Pontuação: {risk_score}")
        st.progress(risk_score / 20)

        st.subheader("Recomendações")
        for item in recommendations:
            st.markdown(f"- {item}")

        if st.button("Gerar relatório Markdown"):
            report = f"""# Relatório de Governança — IA Médica

Data: {datetime.now().isoformat(timespec="seconds")}

## Caso

{case["title"]}

{case["summary"]}

## Classificação de risco

{risk}

Pontuação: {risk_score}

## Recomendações

"""
            for item in recommendations:
                report += f"- {item}\n"

            report += "\n## Observação\nEste relatório é didático e não substitui avaliação médica, jurídica, ética ou regulatória formal.\n"

            Path("reports").mkdir(exist_ok=True)
            out = Path("reports") / f"relatorio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
            out.write_text(report, encoding="utf-8")
            st.success(f"Relatório gerado em {out}")
            st.download_button("Baixar relatório", report, file_name=out.name, mime="text/markdown")
