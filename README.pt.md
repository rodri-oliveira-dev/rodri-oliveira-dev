[English](README.md) | **Português** | [Español (Latinoamérica)](README.es.md)
<!-- cspell:words Español Latinoamérica Português -->

<p>
  <a href="https://rodrioliveira.com/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/ro-architect-mark.dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/ro-architect-mark.light.svg" />
      <img src="assets/brand/ro-architect-mark.light.svg" alt="Monograma RO com link para meu portfólio profissional" width="64" height="64" />
    </picture>
  </a>
</p>

# Rodrigo de Oliveira

**Arquiteto de Software Sênior**

Sou arquiteto de software sênior na CI&T e tenho mais de 20 anos de experiência em engenharia de software. Minha trajetória passa por .NET, sistemas distribuídos e modernização de aplicações corporativas. Hoje, apoio times de engenharia que trabalham com soluções de crédito e empréstimos.

Trabalho com times de engenharia e produto na modernização de sistemas legados. Contribuo com a governança arquitetural ao definir padrões compartilhados para APIs e integrações e uso o que aprendo com o código e com os sistemas em produção para revisar decisões de arquitetura.

## Links profissionais

- [Portfólio profissional](https://rodrioliveira.com/)
- [Currículo](https://rodrioliveira.com/curriculo/)
- [Serviços de consultoria](https://rodrioliveira.com/servicos/)
- [LinkedIn](https://www.linkedin.com/in/rodri-oliveira-dev)
- [NuGet](https://www.nuget.org/profiles/rodri-oliveira-dev)

## Engenharia .NET

Criei o Engenharia .NET para compartilhar o que aprendi sobre engenharia de software com C# e .NET. O projeto reúne capítulos, exemplos de código e laboratórios em português. O conteúdo também está disponível como livro digital gratuito em PDF e EPUB.

- [Repositório](https://github.com/rodri-oliveira-dev/engenharia-dotnet)
- [Índice de capítulos](https://github.com/rodri-oliveira-dev/engenharia-dotnet/blob/main/docs/indice.md)
- [Edições publicadas (PDF e EPUB)](https://github.com/rodri-oliveira-dev/engenharia-dotnet/releases)
- [Estudo de caso no portfólio](https://rodrioliveira.com/case-studies/engenharia-dotnet/)

## Arquitetura de software na prática

<p>
  <picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/profile/software-architecture-in-practice.pt.mobile.dark.png" />
    <source media="(max-width: 767px)" srcset="assets/profile/software-architecture-in-practice.pt.mobile.light.png" />
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile/software-architecture-in-practice.pt.desktop.dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="assets/profile/software-architecture-in-practice.pt.desktop.light.png" />
    <img src="assets/profile/software-architecture-in-practice.pt.desktop.light.png" alt="Diagrama de como negócio, pessoas e tecnologia orientam decisões de arquitetura e ajudam os sistemas a evoluir." width="100%" />
  </picture>
</p>

Os objetivos e as restrições do negócio, a colaboração entre equipes e a tecnologia adequada ao contexto orientam as decisões de arquitetura. Ponderar as alternativas ajuda a construir sistemas que atendam às necessidades de hoje e possam se adaptar a mudanças futuras. O Engenharia .NET é uma referência para estudar essas decisões com exemplos práticos.

## Projetos selecionados

### [ADR Guard](https://github.com/rodri-oliveira-dev/adr-guard)

Conjunto de ferramentas .NET para criar, validar e indexar registros de decisões de arquitetura (ADRs). Ajuda as equipes a acompanhar decisões e revisar as evidências usadas nas análises de impacto e de desvios arquiteturais. [Estudo de caso do ADR Guard](https://rodrioliveira.com/case-studies/adr-guard/)

### [Dapper.FluentMap](https://github.com/rodri-oliveira-dev/Dapper-FluentMap)

Henk Mollema criou o Dapper.FluentMap, e hoje sou o mantenedor. A biblioteca mapeia objetos .NET para colunas de banco de dados quando é preciso estender as convenções do Dapper. Trabalho para preservar a compatibilidade com aplicações existentes à medida que a API evolui. [Estudo de caso do Dapper.FluentMap](https://rodrioliveira.com/case-studies/dapper-fluentmap/)

### [ReliableWebhooks](https://github.com/rodri-oliveira-dev/ReliableWebhooks)

Biblioteca .NET para webhooks de saída. Identificadores estáveis tornam o enfileiramento idempotente. As concessões temporárias de processamento e as novas tentativas sustentam a entrega pelo menos uma vez quando a aplicação usa armazenamento durável. Os destinatários precisam tratar duplicatas. [Estudo de caso do ReliableWebhooks](https://rodrioliveira.com/case-studies/reliable-webhooks/)

### [dotnet-observability-lab](https://github.com/rodri-oliveira-dev/dotnet-observability-lab)

Laboratório executável em .NET e Aspire para estudar processamento assíncrono confiável com Outbox e Inbox, idempotência HTTP e observabilidade com OpenTelemetry. [Estudo de caso do dotnet-observability-lab](https://rodrioliveira.com/case-studies/dotnet-observability-lab/)

### [ComplexityAnalysis.Analyzers](https://github.com/rodri-oliveira-dev/complexity-analyzers)

Analisador Roslyn que sinaliza padrões de C# com possível alto custo e estima a complexidade Big-O quando há evidências suficientes no código. Métricas configuráveis ajudam a detectar regressões durante a compilação e na IDE.

### Projetos complementares

- [POC Arquitetura](https://github.com/rodri-oliveira-dev/poc-arquitetura) explora consistência eventual, falhas e rastreabilidade em serviços distribuídos .NET.
- [Repo Control Center](https://github.com/rodri-oliveira-dev/repo-status-dashboard) acompanha a saúde dos repositórios, CI, versões publicadas e segurança. [Estudo de caso do Repo Control Center](https://rodrioliveira.com/case-studies/repo-control-center/)
- [Agentic Engineering Skills](https://github.com/rodri-oliveira-dev/agentic-engineering-skills) reúne fluxos reutilizáveis para agentes de IA em arquitetura, revisão de código, testes e segurança.

[Ver todos os repositórios](https://github.com/rodri-oliveira-dev?tab=repositories)

## Contribuições open source

Alguns pull requests meus integrados a projetos de terceiros:

- [Ocelot PR #2420](https://github.com/ThreeMammals/Ocelot/pull/2420) corrigiu o mapeamento de timeouts do serviço de destino para HTTP 504, preservando o cancelamento pelo cliente e o comportamento de QoS.
- [MySqlConnector PR #1675](https://github.com/mysql-net/MySqlConnector/pull/1675) removeu a detecção do serviço descontinuado Azure MySQL Single Server e preservou o suporte ao AWS RDS Proxy.
- [OpenCNPJ PR #75](https://github.com/Hitmasu/OpenCNPJ/pull/75) centralizou os downloads externos com timeouts, limites de tamanho, arquivos temporários e limpeza em caso de falha.

O [catálogo de contribuições open source](docs/open-source-contributions.md) reúne esses e outros pull requests e atualiza automaticamente seus estados.

## Governança como código

No meu [repositório .github](https://github.com/rodri-oliveira-dev/.github), reúno políticas e automações reutilizáveis, como padrões de contribuição e segurança, inventário de projetos .NET, detecção de segredos e distribuição controlada de skills para agentes. As mudanças passam por revisão em pull requests, e cada repositório pode adotar suas próprias regras.

## Artigos e publicações

Escrevo sobre arquitetura de software, design orientado ao domínio e .NET. Meus textos estão no [índice de publicações do portfólio](https://rodrioliveira.com/publicacoes/), na [newsletter Café com código](https://www.linkedin.com/newsletters/caf%C3%A9-com-c%C3%B3digo-6880618748047314945) e na [DEV Community](https://dev.to/rodri-oliveira-dev).

## Acessibilidade

[Leia a declaração de acessibilidade](ACCESSIBILITY.md#português).
