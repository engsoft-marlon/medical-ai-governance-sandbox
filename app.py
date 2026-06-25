import json
from pathlib import Path
from datetime import datetime

import streamlit as st

st.set_page_config(page_title="Medical AI Governance Sandbox", layout="wide")

DATA_PATH = Path("data/synthetic/cases.json")

st.title("Medical AI Governance Sandbox")
st.caption("Protótipo didático para avaliação de governança, risco, LGPD, viés e supervisão humana em IA médica.")

cases = json.loads(DATA_PATH.read_text(encoding="utf-8"))

case_names = [c["title"] for c in cases]
selected = st.selectbox("Escolha um caso sintético", case_names)
case = next(c for c in cases if c["title"] == selected)

st.header(case["title"])
st.write(case["summary"])

with st.expander("Descrição completa"):
    st.write(case["description"])

st.subheader("Checklist de governança")

q1 = st.checkbox("Há dado pessoal ou dado sensível envolvido?")
q2 = st.checkbox("O caso envolve população vulnerável ou risco de viés?")
q3 = st.checkbox("A ferramenta de IA influencia diagnóstico, prognóstico, triagem ou conduta?")
q4 = st.checkbox("A decisão final permanece sob responsabilidade médica humana?")
q5 = st.checkbox("O paciente seria informado de forma clara sobre o uso de IA?")
q6 = st.checkbox("Há evidência de validação da ferramenta para o contexto pretendido?")
q7 = st.checkbox("Há registro, rastreabilidade ou justificativa documentada da decisão?")
q8 = st.checkbox("Os dados usados seriam anonimizados, minimizados ou adequadamente protegidos?")

risk_score = 0
risk_score += 2 if q1 else 0
risk_score += 2 if q2 else 0
risk_score += 3 if q3 else 0
risk_score += 0 if q4 else 3
risk_score += 0 if q5 else 2
risk_score += 0 if q6 else 3
risk_score += 0 if q7 else 2
risk_score += 0 if q8 else 3

if risk_score >= 12:
    risk = "ALTO"
elif risk_score >= 7:
    risk = "MODERADO"
else:
    risk = "BAIXO"

st.subheader("Resultado preliminar")
st.metric("Classificação de risco", risk)
st.write(f"Pontuação: {risk_score}")

recommendations = []
if q1:
    recommendations.append("Tratar como operação envolvendo dado pessoal/sensível; aplicar minimização, segurança e finalidade.")
if q2:
    recommendations.append("Avaliar viés algorítmico e impacto em populações vulneráveis.")
if q3:
    recommendations.append("Exigir supervisão médica e impedir decisão automatizada sem revisão humana.")
if not q4:
    recommendations.append("Corrigir o fluxo: a decisão clínica final deve permanecer humana.")
if not q5:
    recommendations.append("Avaliar necessidade de comunicação clara ao paciente sobre o uso de IA.")
if not q6:
    recommendations.append("Não usar clinicamente sem validação apropriada para o contexto.")
if not q7:
    recommendations.append("Registrar justificativa, limitações e responsabilidade pela decisão.")
if not q8:
    recommendations.append("Rever proteção, anonimização, minimização e segurança dos dados.")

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
