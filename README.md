# Python IA Estudos

Repositório de estudo diário para evoluir em Python, backend, dados e IA aplicada com uma base simples, organizada e sustentável.

## Objetivos

- Consolidar fundamentos de Python com prática frequente.
- Evoluir para desenvolvimento backend com foco em APIs e boas práticas.
- Desenvolver base sólida em dados, análise e automação.
- Aplicar IA em projetos pequenos e progressivamente mais úteis.

## Estrutura

```text
.
|-- 01-python-core/
|   |-- README.md
|   `-- exercicios/
|       `-- contador-palavras/
|           |-- README.md
|           |-- solution.py
|           `-- test_solution.py
|-- 02-backend/
|   `-- README.md
|-- 03-dados/
|   `-- README.md
|-- 04-ia-aplicada/
|   `-- README.md
|-- 05-projetos/
|   `-- README.md
|-- .gitignore
|-- pyproject.toml
|-- README.md
|-- ROADMAP.md
`-- STUDY_LOG.md
```

## Como usar

1. Crie e ative um ambiente virtual.
2. Instale as dependencias de desenvolvimento.
3. Execute os testes conforme os exercicios forem sendo adicionados.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .[dev]
pytest
```

## Fluxo de estudo

Este repositorio vai seguir um ciclo enxuto:

1. Codex prepara um exercicio por vez.
2. Voce implementa a solucao em `solution.py`.
3. Voce roda os testes.
4. Codex revisa sua implementacao.
5. Voce refatora.
6. Voce faz o commit.

Regra principal: manter apenas um exercicio ativo por vez em cada etapa de estudo.

## Regras do repositório

- Priorize constancia sobre volume.
- Cada exercicio deve ter enunciado claro, solucao e teste.
- Documente aprendizados no `STUDY_LOG.md`.
- Evite pular fases sem revisar a base anterior.

## Proximos passos

- Finalizar o exercicio ativo atual.
- Registrar o primeiro dia de estudo no `STUDY_LOG.md`.
- Avancar para o proximo modulo somente depois de fechar o exercicio do dia.
