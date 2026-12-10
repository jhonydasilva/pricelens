# PriceLens

Monitoramento de preços em marketplaces brasileiros.

> Em desenvolvimento.

## Por que estou construindo isso?

Quero centralizar o acompanhamento de preços sem precisar consultar
vários marketplaces manualmente todos os dias.

A ideia é cadastrar um produto, definir quanto estou disposto a pagar
e receber uma notificação quando o preço atingir esse valor.

## Escopo

- [ ] Coleta de preços do Mercado Livre
- [ ] Coleta de preços da Amazon Brasil
- [ ] Coleta de preços da Americanas
- [ ] Histórico de preços por produto
- [ ] Cadastro de preços-alvo
- [ ] Notificações pelo Telegram
- [ ] Dashboard de acompanhamento
- [ ] Suporte a múltiplos usuários

## Arquitetura planejada

O backend será responsável pela coleta, normalização e persistência
dos preços. O dashboard consumirá esses dados por uma API REST.

A coleta ficará desacoplada dos serviços de negócio para permitir
que cada marketplace tenha sua própria estratégia de extração.

| Camada | Escolha |
| --- | --- |
| API | Python 3.11 / FastAPI |
| Persistência | PostgreSQL / SQLAlchemy |
| Cache | Redis |
| Coleta | httpx / BeautifulSoup |
| Dashboard | React / Vite |
| Notificações | Telegram Bot API |
| Infraestrutura | Docker Compose |
| Testes | pytest |

## Decisões iniciais

Escolhi PostgreSQL porque o histórico de preços precisa manter
integridade entre produtos, registros de coleta e alertas.

O Redis será utilizado para reduzir consultas repetidas e evitar
processamento desnecessário.

Os coletores serão independentes. Uma mudança no HTML de um
marketplace não deve interromper a coleta dos demais.

## Estado atual

Estrutura inicial do repositório. A coleta de preços e a API
ainda não estão disponíveis.
