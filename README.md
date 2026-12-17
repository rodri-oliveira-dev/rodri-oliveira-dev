**English** | [Português](README.pt.md) | [Español (Latinoamérica)](README.es.md)
<!-- cspell:words Español Latinoamérica Português -->

<p>
  <a href="https://rodrioliveira.com/en/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/ro-architect-mark.dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/ro-architect-mark.light.svg" />
      <img src="assets/brand/ro-architect-mark.light.svg" alt="RO monogram linking to my professional portfolio" width="64" height="64" />
    </picture>
  </a>
</p>

# Rodrigo de Oliveira

**Senior Software Architect**

I'm a Senior Software Architect at CI&T, with more than 20 years in software engineering. My background is in .NET, distributed systems, and enterprise application modernization. I currently support engineering teams working on lending and credit solutions.

I work with engineering and product teams to modernize legacy systems. I contribute to architecture governance through shared API and integration standards, and I use what I learn from the code and from production to revisit architectural decisions.

## Professional links

- [Professional portfolio](https://rodrioliveira.com/en/)
- [Resume](https://rodrioliveira.com/en/resume/)
- [Consulting services](https://rodrioliveira.com/en/services/)
- [LinkedIn](https://www.linkedin.com/in/rodri-oliveira-dev)
- [NuGet](https://www.nuget.org/profiles/rodri-oliveira-dev)

## Engenharia .NET

I created Engenharia .NET to share what I've learned about software engineering with C# and .NET. It brings together chapters, code examples, and labs in Portuguese. It's also available as a free digital book in PDF and EPUB.

- [Repository](https://github.com/rodri-oliveira-dev/engenharia-dotnet)
- [Chapter index](https://github.com/rodri-oliveira-dev/engenharia-dotnet/blob/main/docs/indice.md)
- [Published editions (PDF and EPUB)](https://github.com/rodri-oliveira-dev/engenharia-dotnet/releases)
- [Portfolio case study](https://rodrioliveira.com/en/case-studies/engenharia-dotnet/)

## Software architecture in practice

<p>
  <picture>
    <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/profile/software-architecture-in-practice.en.mobile.dark.png" />
    <source media="(max-width: 767px)" srcset="assets/profile/software-architecture-in-practice.en.mobile.light.png" />
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile/software-architecture-in-practice.en.desktop.dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="assets/profile/software-architecture-in-practice.en.desktop.light.png" />
    <img src="assets/profile/software-architecture-in-practice.en.desktop.light.png" alt="Diagram showing how business, people, and technology inform architectural decisions and help systems evolve." width="100%" />
  </picture>
</p>

Business goals and constraints, collaboration across teams, and technology suited to the context inform architectural decisions. Weighing trade-offs helps build systems that meet today's needs and can adapt to future changes. Engenharia .NET is a reference for studying these decisions through practical examples.

## Selected projects

### [ADR Guard](https://github.com/rodri-oliveira-dev/adr-guard)

A .NET toolkit for creating, validating, and indexing architecture decision records (ADRs). It helps teams track decisions and review the evidence behind architectural impact and drift analyses. [ADR Guard case study](https://rodrioliveira.com/en/case-studies/adr-guard/)

### [Dapper.FluentMap](https://github.com/rodri-oliveira-dev/Dapper-FluentMap)

Henk Mollema created Dapper.FluentMap, and I maintain it today. The library maps .NET objects to database columns when Dapper's default conventions need extending. I work to preserve compatibility with existing applications as the API evolves. [Dapper.FluentMap case study](https://rodrioliveira.com/en/case-studies/dapper-fluentmap/)

### [ReliableWebhooks](https://github.com/rodri-oliveira-dev/ReliableWebhooks)

A .NET library for outbound webhooks. Stable IDs make enqueueing idempotent. Leases and retries support at-least-once delivery when the application uses a durable store. Receivers need to handle duplicates. [ReliableWebhooks case study](https://rodrioliveira.com/en/case-studies/reliable-webhooks/)

### [dotnet-observability-lab](https://github.com/rodri-oliveira-dev/dotnet-observability-lab)

A runnable .NET and Aspire lab for studying reliable asynchronous processing with Outbox and Inbox, HTTP idempotency, and observability with OpenTelemetry. [dotnet-observability-lab case study](https://rodrioliveira.com/en/case-studies/dotnet-observability-lab/)

### [ComplexityAnalysis.Analyzers](https://github.com/rodri-oliveira-dev/complexity-analyzers)

A Roslyn analyzer that flags potentially costly C# patterns and estimates Big-O when the code provides enough evidence. Configurable metrics can flag regressions in builds and IDEs.

### Complementary projects

- [POC Arquitetura](https://github.com/rodri-oliveira-dev/poc-arquitetura) explores eventual consistency, failures, and traceability in distributed .NET services.
- [Repo Control Center](https://github.com/rodri-oliveira-dev/repo-status-dashboard) tracks repository health, CI, releases, and security. [Repo Control Center case study](https://rodrioliveira.com/en/case-studies/repo-control-center/)
- [Agentic Engineering Skills](https://github.com/rodri-oliveira-dev/agentic-engineering-skills) provides reusable workflows for AI coding agents in architecture, review, testing, and security.

[Browse all repositories](https://github.com/rodri-oliveira-dev?tab=repositories)

## Open-source contributions

Selected pull requests merged into projects I contributed to:

- [Ocelot PR #2420](https://github.com/ThreeMammals/Ocelot/pull/2420) fixed the mapping of downstream timeouts to HTTP 504, preserving client cancellation and QoS behavior.
- [MySqlConnector PR #1675](https://github.com/mysql-net/MySqlConnector/pull/1675) removed detection for the retired Azure MySQL Single Server service and preserved AWS RDS Proxy support.
- [OpenCNPJ PR #75](https://github.com/Hitmasu/OpenCNPJ/pull/75) centralized external downloads with timeouts, size limits, temporary files, and cleanup on failure.

The [open-source contribution catalog](docs/open-source-contributions.en.md) tracks these and other pull requests and updates their statuses automatically.

## Governance as code

I keep reusable policies and automation in my [.github repository](https://github.com/rodri-oliveira-dev/.github), including contribution and security standards, a .NET project inventory, secret scanning, and controlled distribution of agent skills. Changes go through pull request review, and each repository can adopt its own rules.

## Articles and publications

I write about software architecture, domain-driven design, and .NET. You can find my work in the [portfolio publication index](https://rodrioliveira.com/en/publications/), in the [Café com código newsletter](https://www.linkedin.com/newsletters/caf%C3%A9-com-c%C3%B3digo-6880618748047314945), and on [DEV Community](https://dev.to/rodri-oliveira-dev).

## Accessibility

[Read the accessibility statement](ACCESSIBILITY.md#english).
