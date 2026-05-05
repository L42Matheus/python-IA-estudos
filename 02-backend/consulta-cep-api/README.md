# Consulta CEP API

Primeiro projeto backend do repositorio.

## Objetivo

Criar uma API com FastAPI que consulte o ViaCEP e exponha um endpoint proprio com validacao, organizacao e tratamento de erros.

## Endpoints

- `GET /api/v1/health`
- `GET /api/v1/ceps/{cep}`

## Regras

- O CEP deve conter exatamente 8 digitos.
- Se o CEP tiver formato invalido, a API retorna `400`.
- Se o CEP nao existir, a API retorna `404`.
- Se o servico externo falhar, a API retorna `502`.

## Estrutura

```text
consulta-cep-api/
|-- .env.example
|-- app/
|   |-- api.py
|   |-- dependencies.py
|   |-- exceptions.py
|   |-- main.py
|   |-- schemas.py
|   |-- core/
|   |   `-- settings.py
|   `-- services/
|       `-- viacep.py
`-- tests/
    `-- test_api.py
```

## Como executar

```powershell
pip install -e .[backend,dev]
cd 02-backend/consulta-cep-api
uvicorn app.main:app --reload
```

## Configuracao

Use o arquivo `.env.example` como base para configurar:

- nome da aplicacao
- versao
- URL base do ViaCEP
- timeout do cliente HTTP

No inicio, os valores padrao ja sao suficientes para estudo.

## Proximo passo de estudo

Depois de entender esta base, o proximo incremento natural e adicionar cache, logs e persistencia.
