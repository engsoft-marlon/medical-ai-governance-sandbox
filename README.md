# Medical AI Governance Sandbox

Protótipo didático para a disciplina **Inteligência Artificial na Medicina**.

O objetivo é oferecer um ambiente simples para alunos e professores simularem decisões sobre uso responsável de IA em saúde, com foco em privacidade, LGPD, supervisão humana, risco, viés, validação e comunicação ao paciente.

Este repositório deve começar apenas com dados sintéticos ou materiais públicos. Não inclua dados reais de pacientes, imagens identificáveis, prontuários, exames, dados biométricos ou imagens cadavéricas reais.

## Demonstração rápida

Vídeo demo: [assets/demo/medical_ai_governance_demo.mp4](assets/demo/medical_ai_governance_demo.mp4)
No app, o vídeo também pode ser aberto pelo botão “Ver demonstração”.

Para rodar localmente:

```bash
streamlit run app.py
```

## Exemplo de relatório gerado

Relatório de exemplo: [reports/relatorio_20260707_104126.md](reports/relatorio_20260707_104126.md)
No app, o relatório também pode ser aberto pelo botão “Ver relatório exemplo”.

## MVP

O MVP recebe um caso clínico fictício e uma ferramenta de IA hipotética. O aluno responde a um checklist de governança e o sistema gera uma matriz de risco e um relatório final.

## Instalação rápida

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Estrutura

```text
docs/               documentação, benchmarking e roteiros
data/synthetic/     casos fictícios
src/                funções auxiliares
tests/              testes
reports/            relatórios gerados localmente
```

## Status

Protótipo inicial. Uso didático. Não é dispositivo médico, não faz diagnóstico, não substitui decisão médica.
