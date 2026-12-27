# 🐝 Worker Colony

**Async Task Queue & Worker Engine in Go**

A concurrent task processing system implementing the worker pool pattern. It demonstrates practical application of Go's concurrency primitives to build a thread-safe, asynchronous job processor with strict state management, Prometheus metrics, and a Jenkins CI pipeline covering both Go and Python integration tests.

## 🏗️ Architecture

The project follows standard Go layout conventions, separating executable code from internal library logic.

```text
worker-colony/
├── cmd/server/              # Application entry point
│   └── main.go              # HTTP server, worker initialization & metrics setup
├── internal/
│   ├── handler/             # HTTP handlers, worker orchestration & metrics
│   │   └── handler.go       # TaskHandler: queue management, worker lifecycle
│   ├── memory-storage/      # Thread-safe storage layer
│   │   ├── memory.go        # InMemoryStorage with sync.RWMutex
│   │   └── memory_test.go   # Storage concurrency tests
│   └── task/                # Domain models & state machine
│       ├── task.go          # Task struct & transition rules
│       └── task_test.go     # State machine validation
├── pytest/                  # Integration tests
│   ├── integration_test.py  # HTTP integration tests against localhost:8080
│   └── requirements.txt     # Python test dependencies
├── Dockerfile               # Multi-stage production image build
├── Jenkinsfile              # CI pipeline (Go + Python stages)
├── go.mod
├── go.sum
└── README.md
```

## 💡 Core Concepts & Design

### The Worker Pool Pattern
Instead of spawning a new goroutine for every incoming request, Worker Colony uses a fixed set of worker goroutines that consume tasks from a shared channel. This approach prevents resource exhaustion and provides predictable performance under load.

### Concurrency & Safety
- **Backpressure via Buffered Channels**: The task queue is a buffered channel (capacity 3). When full, it naturally rejects new work with `503 Service Unavailable`, preventing unbounded memory growth.
- **Thread-Safe State Management**: An in-memory map protected by `sync.RWMutex` allows high-concurrency reads (status checks) while ensuring exclusive access for writes (state updates).
- **Lock-Free Operations**: Task IDs are generated using `atomic.Int64`, avoiding mutex overhead for simple counters.

### Deterministic State Machine
Tasks follow a strict lifecycle: `Pending → Running → Completed/Failed`. Invalid transitions are rejected at the code level, ensuring data integrity without complex database constraints.

### Prometheus Metrics
The server registers Go runtime and process collectors and exposes them on `/metrics`:
- `GET /metrics` — Prometheus metrics endpoint
- `bee_work_handled{worker="<id>"}` — Counter tracking tasks handled by each worker (bee)

### Jenkins CI Pipeline
The `Jenkinsfile` runs the build and tests using Docker agents:
- **Go Build & Test** (`golang:1.27-bookworm`): runs `go version`, `go build`, `go vet`, and `go test -v -race ./...`, then stashes the built `app` binary.
- **Pytest** (`python:3.13-slim`): restores `app`, installs `pytest/requirements.txt`, starts the server, and runs the HTTP integration tests in `pytest/`.

The pipeline uses `agent none` with stage-level Docker agents and requires the Jenkins Docker Pipeline plugin.

## 🚀 Quick Start

### Prerequisites
- Go 1.27.3+ (matches `go.mod`)
- Python 3.13+ and pytest (only for integration tests)
- Docker (optional, for building the container image or running Jenkins agents)

### Build & Run
```bash
# From project root
go run ./cmd/server
```

This starts:
- HTTP server on `localhost:8080`
- 3 worker goroutines processing tasks concurrently
- Prometheus metrics at `http://localhost:8080/metrics`

The HTTP port and worker count are currently set in `cmd/server/main.go`; the queue capacity is set in `internal/handler/handler.go`.

### API Usage

**Submit a Task:**
```bash
curl -X POST http://localhost:8080/task \
  -d "Process this data"
```
*Response: `202 Accepted` with Task ID* (or `503 Service Unavailable` if the queue is full)
```text
task is being processed => ID: 1
```

**Check Task Status:**
```bash
curl http://localhost:8080/task/1
```
*Response:*
```json
{
  "ID": 1,
  "Status": 2,
  "CreatedAt": "2026-11-13T...",
  "Description": "Process this data"
}
```
*Status codes: `0=Pending`, `1=Running`, `2=Completed`, `3=Failed`*

**Prometheus Metrics:**
```bash
curl http://localhost:8080/metrics
```

## 🧪 Testing

### Go Tests
```bash
go test -v -race ./...
```

Go tests cover:
- Task state transition validity
- Concurrent storage access patterns
- Memory storage CRUD operations

### Python Integration Tests
The integration tests in `pytest/` expect the server to be running on `localhost:8080`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r pytest/requirements.txt

# Start the server in another terminal first:
go run ./cmd/server

# Then run the integration tests:
pytest pytest
```

## 🔮 Future Enhancements

- [ ] Priority queue implementation
- [ ] Worker health monitoring & auto-scaling
- [ ] Graceful shutdown handling
- [x] Prometheus metrics integration
- [x] Jenkins CI pipeline
- [x] Python pytest integration tests

## 📄 License

MIT

---

**Built by [Boalq](https://github.com/Boalq)**
