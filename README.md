<div align="center">
  <img src=".github/assets/forgedb-banner.svg" alt="ForgeDB - A database engine written in Python" width="100%">
</div>

<br>

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-TBD-lightgrey?style=for-the-badge)](#license)
[![Status](https://img.shields.io/badge/Status-In_Development-orange?style=for-the-badge)](#development-progress)
[![Course](https://img.shields.io/badge/Learning_Reference-Code_With_Sep-red?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/playlist?list=PLWRwj01AnyEtjaw-ZnnAQWnVYPZF5WayV)

**A learning-focused database engine built from first principles in Python**

*Storage · B+Trees · Indexing · Caching · Buffers · CRUD*

[Overview](#-overview) · [Features](#-planned-features) · [Architecture](#-architecture) · [Roadmap](#-development-progress) · [Playlist](#-learning-reference)

</div>

---

## 🔥 Overview

**ForgeDB** is an educational database engine built in Python from first principles. It explores how database systems store records, organize indexes, move pages in and out of memory, and expose reliable database operations.

The project follows the concepts demonstrated in Code With Sep's **["Write a database from scratch"](https://www.youtube.com/playlist?list=PLWRwj01AnyEtjaw-ZnnAQWnVYPZF5WayV)** playlist and independently implements those concepts in Python.

> [!IMPORTANT]
> ForgeDB is a learning project. It is not a drop-in replacement for SQLite, PostgreSQL, or MySQL. The objective is clarity, experimentation, and deep understanding of database internals.

<div align="center">

```mermaid
flowchart LR
    A[Python API] --> B[Database Operations]
    B --> C[Index Layer]
    B --> D[Record Storage]
    C --> E[B+Tree Index]
    C --> F[Bitmap Index]
    D --> G[Page Storage]
    E --> H[Page Buffer]
    F --> H
    G --> H
    H --> I[(Binary Database Files)]
```

</div>

---

## 🎯 Project goals

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🧠 Understand</h3>
      Learn how indexes, pages, records, caches, and locks work beneath a database API.
    </td>
    <td width="33%" valign="top">
      <h3>🛠️ Build</h3>
      Implement a real disk-backed engine instead of using SQLite or another existing database internally.
    </td>
    <td width="33%" valign="top">
      <h3>🔬 Experiment</h3>
      Inspect binary files and benchmark storage, indexing, and page-management decisions.
    </td>
  </tr>
</table>

Core concepts explored by ForgeDB:

- Disk-based record and index storage
- Binary page layout and data alignment
- B+Tree insertion, search, split, merge, and deletion
- Unique and non-unique indexes
- Null handling and zero differentiation
- Bitmap and list-backed indexes
- Page buffers and LRU-style caching
- Reader-writer locks
- Database CRUD operations
- Serialization and deserialization

---

## ✨ Planned features

### 🧱 Storage engine

- [ ] Create and open database files
- [ ] Allocate and release pages
- [ ] Store fixed-width and variable-width records
- [ ] Track free and occupied space
- [ ] Implement stable record identifiers
- [ ] Support close/reopen persistence
- [ ] Implement graceful shutdown

### 🌳 Index engine

- [ ] Implement an in-memory B+Tree
- [ ] Implement B+Tree node insertion
- [ ] Implement B+Tree search
- [ ] Implement node splitting
- [ ] Implement key deletion and node merging
- [ ] Serialize B+Tree nodes to binary pages
- [ ] Persist the root node
- [ ] Support non-unique indexes
- [ ] Experiment with bitmap indexes

### ⚡ Buffer and cache

- [ ] Implement a page buffer
- [ ] Track clean and dirty pages
- [ ] Implement page pinning
- [ ] Implement LRU page replacement
- [ ] Flush dirty pages safely
- [ ] Add disk I/O inspection tools

### 🔍 Database operations

- [ ] Insert records
- [ ] Read records
- [ ] Update records
- [ ] Delete records
- [ ] Scan tables
- [ ] Search by index
- [ ] Filter with comparisons
- [ ] Handle nullable fields

### 🧪 Quality and tooling

- [ ] Unit tests for every storage component
- [ ] Property-based tests for the B+Tree
- [ ] Binary file hex inspection
- [ ] Benchmarks for storage and index operations
- [ ] Example applications
- [ ] API documentation

---

## 🏗️ Architecture

ForgeDB is divided into replaceable layers so each database concept can be understood and tested independently.

```text
┌──────────────────────────────────────────────────────────┐
│                    Python API / Database                 │
├──────────────────────────────────────────────────────────┤
│                 Table and CRUD Operations                │
├───────────────────────────┬──────────────────────────────┤
│        Index Layer        │         Record Layer        │
│  B+Tree · Bitmap · Cache  │  Schemas · Serialization   │
├───────────────────────────┴──────────────────────────────┤
│                    Storage Managers                      │
├───────────────────────────┬──────────────────────────────┤
│        Page Buffer        │      Binary File Manager    │
└───────────────────────────┴──────────────────────────────┘
```

### Data flow

```mermaid
sequenceDiagram
    participant Client
    participant Database
    participant Index
    participant Buffer
    participant Disk

    Client->>Database: insert(record)
    Database->>Index: locate or create key
    Index->>Buffer: request data page
    Buffer->>Disk: load page if not cached
    Disk-->>Buffer: page bytes
    Buffer-->>Index: page object
    Database->>Buffer: write record
    Buffer-->>Client: record identifier
```

The architecture is a target design. Components will be introduced incrementally; the implementation will not claim production-ready guarantees before the corresponding behavior is implemented and tested.

---

## 📁 Project structure

```text
ForgeDB/
├── .github/
│   └── assets/
│       └── forgedb-banner.svg
├── src/
│   └── forgedb/
│       ├── __init__.py
│       ├── database.py
│       ├── table.py
│       ├── operations/
│       ├── storage/
│       ├── index/
│       └── buffer/
├── tests/
├── examples/
├── docs/
├── pyproject.toml
├── LICENSE
└── README.md
```

---

## 🚀 Development progress

| Area | Status |
|---|:---:|
| Repository setup | 🟡 In progress |
| B+Tree concepts | ⬜ Planned |
| B+Tree implementation | ⬜ Planned |
| Binary node serialization | ⬜ Planned |
| Index storage manager | ⬜ Planned |
| Page and record storage | ⬜ Planned |
| Page buffer and cache | ⬜ Planned |
| Insert and update operations | ⬜ Planned |
| Select and delete operations | ⬜ Planned |
| Non-unique indexes | ⬜ Planned |
| Bitmap indexes | ⬜ Planned |
| Reader-writer locks | ⬜ Planned |
| Basic CRUD showcase | ⬜ Planned |

**Legend:** ✅ Complete · 🟡 In progress · ⬜ Planned

---

## 🎓 Learning reference

The primary reference is Code With Sep's **[Write a database from scratch](https://www.youtube.com/playlist?list=PLWRwj01AnyEtjaw-ZnnAQWnVYPZF5WayV)** playlist.

- **Creator:** [Code With Sep](https://www.youtube.com/@CodeWithSep)
- **Episode 1:** [Introduction to the series](https://www.youtube.com/watch?v=HHO2K23XxbM)
- **Reference implementation:** [Testudo](https://github.com/sepgh/testudo)
- **B+Tree reference:** [B Trees and B+ Trees](https://www.youtube.com/watch?v=aZjYr87r1b8)

ForgeDB is an independent Python implementation. It does not copy or translate the author's Java source code and should be understood as my own implementation of the concepts taught in the playlist.

### Episode roadmap

<details>
<summary><b>View the 15-episode learning roadmap</b></summary>

| # | Topic |
|---:|---|
| 1 | Introduction to the series |
| 2 | Indexing |
| 3 | B+Tree |
| 4 | B+Tree node binary representation |
| 5 | Index files, data alignment, and the problem with zero |
| 6 | Index storage manager |
| 7 | Index management, cache, and locks |
| 8 | Using indexes and inspecting index files |
| 9 | Project updates |
| 10 | Bitmaps and non-unique indexes |
| 11 | B+Tree deletion algorithm |
| 12 | Bitmap implementation in detail |
| 13 | Page buffer |
| 14 | Gluing the pieces together: operations and review |
| 15 | Basic CRUD showcase |

</details>

---

## 🧩 Example API goal

The public API may evolve, but the target developer experience is:

```python
from forgedb import Database

db = Database.open("forge.db")

users = db.create_table(
    "users",
    {
        "id": "int",
        "name": "text",
        "email": "text",
    },
)

users.create_index("id")

record_id = users.insert(
    id=1,
    name="Alice",
    email="alice@example.com",
)

row = users.find(record_id=record_id)
users.update(record_id=record_id, name="Alicia")
users.delete(record_id=record_id)

db.close()
```

> [!NOTE]
> The API above represents the intended interface, not a guarantee that every method is currently implemented.

---

## 🛠️ Development workflow

1. Implement small, independently testable data structures.
2. Add B+Tree tests before disk serialization.
3. Define a documented binary page format.
4. Build storage managers around tested structures.
5. Add caching after the read/write path is stable.
6. Connect indexes and record storage to database operations.
7. Add locking, then concurrency tests.
8. Validate persistence through close/reopen cycles.
9. Add benchmarks and binary inspection tools.

---

## 🧪 Testing

Testing will cover both in-memory behavior and persistence across real files.

- B+Tree insertion, search, split, merge, and deletion
- Binary layout and round-trip serialization
- Root-node persistence
- Record alignment and padding
- Page pinning and cache eviction
- Dirty page flushing
- CRUD operations across close/reopen cycles
- Reader-writer lock behavior
- Corruption and malformed-page recovery paths

```bash
python -m pytest
```

---

## ⚙️ Requirements

- Python 3.10+
- Standard library preferred for the core engine
- No external database engine in the initial implementation
- Cross-platform binary file handling
- `pytest` for the test suite

---

## 📦 Installation

Installation and package usage will be documented after the first runnable release is available.

```bash
git clone https://github.com/<your-username>/ForgeDB.git
cd ForgeDB
python -m pip install -e .
```

---

## 🚧 Scope and limitations

ForgeDB is intentionally not described as a production database.

The project does **not** initially promise:

- SQL-92 support
- Full ACID guarantees
- A network server or protocol
- Replication
- Distributed storage
- Advanced crash recovery
- Multi-process transactions
- Production security features

These areas may become future milestones only after the core engine is stable.

---

## 🤝 Contributing

Contributions are welcome after the first public implementation establishes its core API and file format.

Good starting points include:

- B+Tree tests
- Binary serialization helpers
- Storage documentation
- Benchmarks
- Example programs
- Page inspection tools
- Bug fixes with reproducible tests

Please keep changes focused and explain both the implementation and the database concept behind them.

---

## 🌟 Acknowledgements

- [Code With Sep](https://www.youtube.com/@CodeWithSep) for the *Write a database from scratch* learning series
- [Testudo](https://github.com/sepgh/testudo), the Java reference implementation linked by the series
- The authors of the B+Tree, storage, indexing, bitmap, caching, and locking concepts implemented in this project

---

## 📜 License

A license will be added before the first public release. Until then, all rights remain reserved unless explicitly stated otherwise.

---

<div align="center">

**ForgeDB — Learn database internals by building them.**

</div>
