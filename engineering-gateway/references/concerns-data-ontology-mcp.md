# DATA ONTOLOGY, DIGITAL TWIN, AND MCP STANDARD

## Purpose
Establishes mandatory architectural and implementation boundaries for domain data modeling (ontologies), state-modifying actions, digital twins, deterministic reconciliation, and Model Context Protocol (MCP) tool interfaces.

---

## Core Rules

### 1. Entity Contracts & Domain Models
- Every project exposing domain data or state MUST publish strongly typed entity contracts using Pydantic (v2 preferred), dataclasses, or JSON Schema.
- Untyped dictionaries (`dict[str, Any]`), unstructured string payloads, or raw unvalidated JSON are forbidden across service boundaries.
- **Universal Base Entity Pattern**: Domain entities SHOULD inherit from a common base contract:
  ```python
  class BaseEntity(BaseModel):
      id: str                      # Globally unique, domain-scoped deterministic ID (e.g., node_mac_mini, doc_102)
      name: str                    # Human-readable title or label
      entity_type: str             # e.g., InfraNode, Container, Document, Transaction, Project
      domain: str                  # e.g., infrastructure, finance, health, smart_home, code
      status: str                  # Domain status (HEALTHY, DEGRADED, RECEIVED, OVERDUE)
      metadata: Dict[str, Any]     # Polymorphic JSON payload for domain-specific attributes
      updated_at: Optional[str]    # ISO 8601 UTC timestamp
  ```
- **Deterministic ID Schema**: Entity IDs MUST be deterministic, human-readable, and prefixed by domain (e.g. `node_mac_mini`, `container_caddy`, `doc_hdfc_aug26`, `proj_ontology`). Random UUIDs should only be used for append-only transaction/audit events.

### 2. Abstract Harvester Plugin Protocol
To prevent "jugaad" (hacky glue code) when incorporating new areas of life or infrastructure:
- Every ingestion source MUST implement the standardized `BaseHarvester` interface:
  ```python
  class BaseHarvester(ABC):
      domain: str
      name: str

      @abstractmethod
      def harvest(self) -> HarvestResult:
          """
          Returns:
            - entities: List[BaseEntity] (current state snapshots)
            - relations: List[Relation]   (directed graph edges)
            - events: List[Event]         (append-only timeline entries)
          """
          pass
  ```
- **Zero-Migration Extensibility**: Adding a new life or system domain (e.g., banking transactions, gym workouts, car telematics) MUST NOT require database schema migrations. Dropping a new `harvesters/<domain>_harvester.py` into the harvester registry must auto-discover and project entities into polymorphic storage (`entities.db`).
- **Agentless Ephemeral Harvesting Over Daemons**: Prefer agentless pull (e.g. single-shot SSH/PowerShell/API execution) over installing 24/7 background agent daemons on remote hosts. Preserve a **0 MB idle RAM footprint** across nodes.

### 3. Deterministic Grounding & Relation Discovery (Zero Hallucination)
Relationships between disparate domain entities (e.g., *Credit Card Statement* $\rightarrow$ *Oracle VPS*) must never be guessed by non-deterministic LLMs:
- **3-Layer Deterministic Resolution**:
  1. **Ground Truth Extraction**: Extract text via local OCR (Tesseract / ocrmypdf) and structured metadata from source applications (e.g. Paperless-ngx, ERP, Git).
  2. **Exact Signature & Vendor Matching**: Scan OCR text and metadata for hard signatures:
     - Exact IP addresses (e.g., `141.148.220.76` $\rightarrow$ `node_edge_web`).
     - Domain names / hostnames (`home.rounakbajpayee.com` $\rightarrow$ `caddy`).
     - Vendor catalog rules in code (e.g. `Vendor("Oracle Cloud")` $\rightarrow$ VPS hosts).
  3. **Multi-Hop Directed Graph Traversal**: Project relations into a directed graph (`source_id -[PREDICATE]-> target_id`). Store in SQLite WAL `relations` table and embedded graph engines (e.g. KùzuDB) for sub-millisecond Cypher path traversals.
- **Blast-Radius Calculations**: Systems MUST support deterministic impact analysis (DAG solver) following `DEPENDS_ON`, `HOSTED_ON`, and `PAYS_FOR` edges to answer: *"What breaks if this node, card, or service goes down?"*

### 4. Deterministic State Machines & Reconciliation Loops
- **Finite State Machines (FSMs)**: Critical entities with lifecycle stages (containers, invoices, deployments) MUST have explicit FSM transition matrices:
  - Container: `STOPPED` $\leftrightarrow$ `STARTING` $\rightarrow$ `HEALTHY` $\leftrightarrow$ `DEGRADED`.
  - Invoices: `RECEIVED` $\rightarrow$ `DUE_SOON` $\rightarrow$ `PAID` $\rightarrow$ `ARCHIVED`.
  - Illegal state transitions MUST be rejected programmatically with structured error codes.
- **Kubernetes-Style Autonomous Reconciler**: Systems managing infrastructure or services MUST implement a reconciliation loop comparing observed real-world state against declarative target state (`desired_state.yaml`). Auto-healing restarts or rollbacks must be rate-limited with max-retry caps and circuit breakers.

### 5. Multi-Tier Sliding Deltas
Static 24-hour windows conflate incident response with trend analysis. Digital twins and life OS ontologies MUST use **Multi-Tier Sliding Windows**:
- **T0: Drift / Anomaly (~15 min run-to-run)**: Catches immediate state transitions (crashes, disk drops, VPS timeouts). Triggers high-priority alerts and automated self-healing.
- **T1: Operational (24h Daily Briefing)**: Catches changes since yesterday morning (new invoices received, commits pushed, daily net storage delta). Powers executive summaries.
- **T2: Velocity / Trend (7d & 30d)**: Computes consumption velocity and forecasting (e.g., days until disk exhaustion, month-to-date recurring bills, stale git repositories).
- **Storage Strategy**: All state modifications MUST append to an immutable SQLite WAL `events` ledger. Sliding windows are computed on demand as indexed SQL range queries (`WHERE timestamp >= datetime('now', '-X')`) with zero background timeseries RAM overhead.

### 6. MCP Server & Governed Tool Boundaries
Reusable application features or digital twin states SHOULD expose governed MCP wrappers (e.g., FastMCP or native MCP SDK):
- **Read vs. Mutating Demarcation**:
  - **Queries (Read-Only)**: Side-effect free, idempotent, safe to execute without human approval.
  - **Actions (Mutating)**: Enforce validation guards, record caller lineage, verify FSM state, and require confirmation gates for high-risk actions.
- **Fast-Path Situational Briefings**: The ontology MCP server MUST expose a sub-5ms, compact snapshot endpoint (e.g. `get_situational_briefing()`, ~200 tokens) designed specifically for low-latency voice and ambient executive agents.
- **Naming & Descriptions**: Tool names MUST use `snake_case` with explicit action verbs (`get_`, `query_`, `request_action_`, `simulate_blast_radius_`). Descriptions must explicitly document required parameters, expected performance characteristics, and safety guardrails.
- **Error Handling**: Tools MUST catch internal exceptions and return structured JSON error payloads to the LLM agent rather than raising unhandled process crashes.
