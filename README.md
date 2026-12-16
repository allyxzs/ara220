# ARA 220 — Vizinhança Conectada

![Demonstração do ARA 220](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do ARA 220">

**Comunicação e ajuda mútua entre vizinhos — o mural do bairro que junta quem pede com quem oferece.**

O ARA 220 monta o mural local de pedidos e ofertas do bairro e encontra matches de ajuda mútua: mesma categoria, quadra perto primeiro, urgência pesando. Mostra o mapa do quarteirão em grade, quem ficou sem par e os pedidos por urgência. Python só com a biblioteca padrão.

## O que ele faz

- **Mapa de quarteirão em grade** — 16 quadras, com contagem de pedidos/ofertas em cada uma.
- **Mural de pedidos e ofertas** lado a lado, com categoria em chip e urgência nos pedidos.
- **Matches pontuados** — proximidade de quadra e urgência decidem quem combina com quem; cada oferta casa uma vez.
- **Sem par explícito** — pedido sem oferta correspondente continua visível, não some.
- **Segredos mascarados** nas descrições, em qualquer saída.


## Formato de entrada

Arquivo JSON com `bairro` e `itens` (`tipo`: `pedido`/`oferta`, `categoria`, `descricao`, `nome`, `quadra` no formato `Q3`, `urgencia` de 1 a 5). Veja `exemplo/bairro-exemplo.json`.

## Demonstração (saída real conferida)

```console
$ ./bin/ara220 demo
ARA 220 — Vizinhança Conectada · Vila das Palmeiras
Mural: 4 pedidos e 4 ofertas em 4 quadras
Matches de ajuda mútua (mesma categoria, quadra perto primeiro):
  Dona Cida (Q3) pede carona → Rafa (Q3) oferece “saio de carro às 8h todo dia” · 125 pontos
  Dona Cida (Q3) pede ferramenta → Seu Jorge (Q4) oferece “furadeira e escada emprestáveis” · 105 pontos
  Marta (Q7) pede aula → Rafa (Q3) oferece “aulas de violão aos sábados” · 70 pontos
Ainda sem par no mural:
  Léo (Q5) — pet: quem alimenta o gato no feriado? token=•••• (urgência 4)
Pedidos por urgência:
  urgência 5 · Dona Cida (Q3) — carona: carona ao posto de saúde na quinta
  urgência 4 · Léo (Q5) — pet: quem alimenta o gato no feriado? token=••••
  urgência 3 · Dona Cida (Q3) — ferramenta: furadeira por uma tarde
  urgência 2 · Marta (Q7) — aula: reforço de matemática para o filho
```

![Interface do ARA 220](assets/print.png)

![Gráfico da demo](assets/grafico.svg)

## Como rodar

```console
./bin/ara220 demo
./bin/ara220 mural exemplo/bairro-exemplo.json
./bin/ara220 grafico assets/grafico.svg
./bin/ara220 serve   # http://127.0.0.1:2200
```

A página e a API ficam só em `http://127.0.0.1:2200` — nada é exposto
para a rede. Sem dependências externas: só a biblioteca padrão da linguagem.

## API JSON (local)

- `GET /api/health` → `{"ok":true,"agente":"ara220","porta":2200}`
- `GET /api/demo` → resumo da demo em JSON
- `POST /api/mural` → corpo no formato de entrada; devolve pedidos, ofertas, matches, sem-par, categorias e quadras

## Testes

```console
make check
```

`make check` roda a suíte, regenera o gráfico em `/tmp` e confere byte a
byte com `assets/grafico.svg`, além de executar a demo e o comando principal
no arquivo de exemplo.

## Privacidade

Tudo roda na sua máquina: sem nuvem, sem telemetria, sem CDN. Comunicação
externa só aconteceria com endereço ou credencial que você mesmo indicar —
por padrão, tudo é simulação local determinística offline. Segredos ou
tokens que aparecerem nas notas de entrada são mascarados em qualquer saída
(CLI, API e página), nunca ecoados por inteiro. Os dados da demo e do
exemplo são fictícios, com data de referência fixa.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja `LICENSE`.
