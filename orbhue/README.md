# ORBHUE
### A living-world civilization simulation

**Autonomous characters. Persistent world state. Player-driven civilization.**

[Website](https://orbhue.com) · [Technical overview](#technical-overview) · [Architecture](#architecture-at-a-glance) · [Development status](#development-status)

---

## The idea

Orbhue is an ambitious civilization simulation built around a simple question:

> What if the world kept creating new stories even when no players were online?

Instead of treating the world as a static background, Orbhue is designed around persistent character identity, meaningful choices, physical actions, and a civilization that evolves through its inhabitants.

Its long-term design goal is an environment where characters act for reasons, where resources and construction matter, and where the past remains discoverable.

## Technical overview

| Area | Technology / design |
| --- | --- |
| Game client | **Godot** — world rendering, player movement, HUD and interactions |
| Data platform | **Supabase** — account-backed persistence and world/player data |
| Simulation | World progression, agent decisions and physical actions are core development areas |
| Agent model | **Need → Purpose → Goal → Plan → Action → Reason → Life Goal** is the intended decision framework |
| In-world economy | **OrbCoins** and material/resource systems, with authoritative accounting a priority |
| Multiplayer & social | Player identity, interaction with other Orbs and Orb Chat |
| World development | Plots, buildings, knowledge progression, tasks, companions and settlement growth |
| Observability | A **Chronicle** concept for recording and discovering what happens in the world |

*This table describes the project stack and its technical direction. It is not a claim that every listed system is complete, autonomous, or verified in production.*

## Architecture at a glance

The diagram below is an **illustrative architecture**, showing the intended separation of responsibilities rather than a verified deployment map.

```mermaid
flowchart TD
    A["Godot client — world, HUD, interactions"] --> B["Authenticated application requests"]
    B --> C["Authoritative state / persistence layer"]
    C <--> D[("Supabase — player and world data")]
    E["World simulation & agent action processing"] --> C
    C --> F["Player progress, plots, resources & economy"]
    C --> G["Chronicle / world history"]
    C --> A
```

### Engineering principles

**1. Persistence before spectacle.** Player identity, buildings, knowledge, progression and wallet state should survive restarts and failed connections.

**2. The world must have rules.** Buildings should depend on available materials, valid locations and authorized actions. Consequences should be represented as state changes, not merely as text.

**3. Characters need reasons to act.** An Orb should have a need, a purpose and a grounded action rather than relying entirely on repetitive scripted dialogue.

**4. Economics need an audit trail.** OrbCoin changes should be server-authorized, reconcilable and resistant to duplicate updates.

**5. Social interaction should be part of the simulation.** Orb Chat, relationships and nearby characters should connect to actual in-world identities and context.

These are the product's guiding engineering requirements, not a blanket assertion that they have all passed production validation.

## What makes Orbhue different

Orbhue is being designed as a **simulation first, game second**:

- **Persistent identities:** player and character histories are intended to continue across sessions.
- **Physical progression:** land, construction, tools, resources and knowledge are tied to in-world development.
- **Reasoned agents:** decisions aim to connect needs and goals to observable actions.
- **World continuity:** the target is a civilization whose events are worth revisiting after time away.
- **A visible economy:** OrbCoins and material supply create constraints on what can happen.

## Development status

**Active development — not represented here as production-complete.**

The confirmed top-level technology pairing is **Godot + Supabase**. Active work includes simulation continuity, state reliability, agent dialogue, world actions, economy integrity and mobile presentation. Individual features should only be considered verified after live tests.

This repository contains a **public technical overview**, not Orbhue's private game source, credentials, backend configuration, database schema or production infrastructure.

## Explore Orbhue

**Website:** https://orbhue.com

For demonstrations, technical discussions, partnerships and development updates, begin with the project website.

---

*Orbhue is a proprietary project. This documentation is shared for public information and technical discussion; it does not grant a license to private source code or associated assets.*
