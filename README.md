# ForgeDB

ForgeDB is a Python implementation of a small database engine created for learning how database systems work from the inside. It follows the concepts demonstrated in the **[Write a database from scratch](https://www.youtube.com/playlist?list=PLWRwj01AnyEtjaw-ZnnAQWnVYPZF5WayV)** video series by **Code With Sep**.

The project is an independent Python implementation inspired by the series. It is not a Python port of the author's source code, and it will not copy the reference implementation. The goal is to understand the concepts and build the components ourselves.

## Why this project exists

Most developers use databases every day but rarely implement the machinery beneath SQL and CRUD operations. ForgeDB will provide hands-on experience with:

- Disk-based record and index storage
- B+Trees and binary page layouts
- Index management
- Page buffers and caching
- Locks and concurrency fundamentals
- Non-unique indexes, bitmaps, and null values
- Deletion, page splitting, and data alignment
- Connecting storage, indexes, and database operations

## Learning reference

The main reference is:

- [Write a database from scratch playlist](https://www.youtube.com/playlist?list=PLWRwj01AnyEtjaw-ZnnAQWnVYPZF5WayV)
- Creator: [Code With Sep](https://www.youtube.com/@CodeWithSep)
- Reference implementation mentioned in the series: [Testudo](https://github.com/sepgh/testudo)

### Episode roadmap

| Episode | Topic |
|---|---|
| 1 | Introduction to the series |
| 2 | Indexing |
| 3 | B+Tree |
| 4 | B+Tree node binary representation |
| 5 | Index files, data alignment, and storing zero |
| 6 | Index storage manager |
| 7 | Index management, cache, and locks |
| 8 | Using indexes and inspecting index files |
| 9 | Project updates |
| 10 | Bitmaps and non-unique indexes |
| 11 | B+Tree deletion algorithm |
| 12 | Bitmap implementation |
| 13 | Page buffer |
| 14 | Database operations and integration |
| 15 | Basic CRUD showcase |

The roadmap is based on currently published playlist episodes and may expand over time.

## Planned features

### Initial milestone

- Create and open database files
- Store fixed-layout and variable-length records
- Assign stable record identifiers
- Implement basic page and block management
- Add insert, read, update, and delete operations

### Index milestone

- Implement a B+Tree
- Insert, search, update, and delete index keys
- Split and merge nodes
- Serialize nodes to binary files
- Track the root node
- Handle alignment and padding

### Storage milestone

- Separate table data and index storage
- Implement an index storage manager
- Add a page buffer or cache
- Support dirty pages and page replacement
- Avoid accidental overwriting of page data

### Query milestone

- Implement a minimal Python query API
- Support table and index selection
- Scan tables
- Search by indexed values
- Connect CRUD operations to storage and indexes

### Advanced milestone

- Support non-unique indexes
- Add bitmap-based index structures
- Represent null values safely
- Explore locking and concurrency
- Add basic tests and file-format inspection tools

## Proposed architecture

ForgeDB will be developed in replaceable layers:

```text
Python API
    |
Database / Table operations
    |
Index layer                   Record layer
    |                             |
B+Tree / Bitmap indexes       Page and record storage
    |                             |
Index Storage Manager        Data Storage Manager
    \                             /
             Page Buffer / Cache
                      |
                 Binary files
```

This is a target architecture, not a claim that the first implementation will contain every layer.

## Project structure

The repository structure may evolve, but the intended layout is:

```text
ForgeDB/
├── README.md
├── LICENSE
├── pyproject.toml
├── src/
│   └── forgedb/
│       ├── __init__.py
│       ├── database.py
│       ├── table.py
│       ├── storage/
│       ├── index/
│       └── buffer/
├── tests/
├── examples/
└── docs/
```

## Suggested development workflow

1. Start with small in-memory data structures.
2. Add B+Tree tests before disk serialization.
3. Implement a binary page format with explicit alignment rules.
4. Build storage and index managers around the tested structures.
5. Add caching and locking only after the basic read/write path works.
6. Expose the engine through a minimal Python API.
7. Run end-to-end CRUD tests against real files.
8. Add file inspection and debugging tools.

## Example API goals

The exact API is not final. ForgeDB may eventually offer an interface similar to:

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

row_id = users.insert(
    {
        "id": 1,
        "name": "Alice",
        "email": "alice@example.com",
    }
)

row = users.find(row_id=row_id)
users.update(row_id=row_id, name="Alicia")
users.delete(row_id=row_id)

db.close()
```

## Requirements

The implementation will target:

- Python 3.10 or newer
- No database engine dependency for the core implementation
- Standard-library modules where practical
- Cross-platform file and binary handling

Exact dependencies will be documented after the first runnable version is established.

## Installation

Installation instructions and the first release will be added after the initial implementation is available.

## Testing

Testing will cover both behavior and persistence:

- B+Tree insertion, search, deletion, and split behavior
- Binary page layout and round-trip serialization
- Root-node persistence
- Record alignment and padding
- Page cache behavior
- CRUD operations across database close/reopen cycles
- Concurrency behavior where applicable

For the first implementation, the simplest test command should be:

```bash
python -m pytest
```

## Learning goals

This project is intended to answer questions such as:

- How is a database record stored on disk?
- How does a B+Tree accelerate indexed searches?
- What is a database page?
- Why do alignment and binary layout matter?
- How does a database buffer cache modify disk pages?
- How are locks used during record and index operations?
- How do deletes and bitmap structures affect storage?

## Scope

ForgeDB is an educational database engine, not a production database. The current goal is clarity and correctness for core concepts. It does not promise:

- SQL-92 compliance
- ACID guarantees in the initial version
- Network protocols
- Multi-user replication
- Distributed storage
- Production-grade crash recovery

Advanced database features may be considered after the storage and index foundations are stable.

## Contributing

Contributions are welcome after the core API and file format are documented. Good first contributions include:

- Unit tests
- Data structure documentation
- Binary serialization helpers
- Benchmarks
- Example programs
- Bug fixes with reproducible tests

Please keep changes focused and explain both the implementation and the database concept behind them.

## Acknowledgements

- [Code With Sep](https://www.youtube.com/@CodeWithSep) for the reference “Write a database from scratch” learning series
- [Testudo](https://github.com/sepgh/testudo), which is referenced in the series
- The developers and researchers who published the B+Tree, storage, indexing, bitmap, and buffer-management concepts used by the project

## Disclaimer

This project is built for education and experimentation. It follows the concepts presented in the reference series while being implemented independently in Python.
