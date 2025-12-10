# gRPC URL Service

A simple Python-based gRPC application that allows a client to submit a URL to a server.  
The server validates the URL and responds with a status: **received**, **denied**, or **error**.

This project includes:
- A gRPC `.proto` definition (`URL_service.proto`)
- A Python gRPC server (`server.py`)
- A Python client (`send.py`)
- A configurable client settings file (`client_config.json`)

---

# Requirements & Setup

## 1. Ensure Python 3 is installed
Check with:
```bash
python3 --version
```

## 2. Ensure pip is installed
On Fedora:
```bash
sudo dnf install python3-pip -y
```

On Ubuntu/Debian:
```bash
sudo apt install python3-pip -y
```

## 3. Install gRPC dependencies
Install both the runtime and gRPC code generator:

```bash
pip install grpcio grpcio-tools
```

These provide:
- `grpcio` — the gRPC runtime for Python  
- `grpcio-tools` — needed for generating Python code from `.proto`  

---

# Generating gRPC Code From `.proto`

If you edit `URL_service.proto`, regenerate the Python stub files using:

```bash
python3 -m grpc_tools.protoc \
    -I . \
    --python_out=. \
    --grpc_python_out=. \
    URL_service.proto
```

This produces the required imports:

- `URL_service_pb2.py`
- `URL_service_pb2_grpc.py`

These two files **must** exist before running the server or client.

---

# Running the Server

Before starting the server, note:

**The server binds to whatever address and port you configure inside `server.py`.**  
By default, it listens on:

```
0.0.0.0:50051
```

Start the gRPC server:

```bash
python3 server.py
```

Stop the server with:
- `Ctrl + C` if running in the foreground  
- `kill <pid>` if running in the background  

---

# Client Configuration

The client reads its connection settings from `client_config.json`.

Example:

```json
{
  "server": "localhost",
  "port": 50051
}
```

You may change it to:

```json
{
  "server": "your.domain.net",
  "port": 443
}
```

or:

```json
{
  "server": "192.168.1.50",
  "port": 50051
}
```

---

# Running the Client

Send a URL to the server using:

```bash
python3 send.py --"https://example.com"
```

Or without the `--` prefix:

```bash
python3 send.py "https://example.com"
```

Example output:

```
[Client] Connecting to localhost:50051...
[Client] Server response:
  status: received
  detail: URL accepted successfully.
```

If invalid:

```
status: denied
```

If something unexpected happens:

```
status: error
```

---

# Project Structure

```
.
├── server.py
├── send.py
├── URL_service.proto
├── URL_service_pb2.py
├── URL_service_pb2_grpc.py
└── client_config.json
```

---

# How It Works

### Server:
- Accepts a URL from the client  
- Validates it (must begin with `https://`)  
- Returns `received`, `denied`, or `error`  

### Client:
- Loads destination server/port from config  
- Sends a `UrlRequest` over gRPC  
- Prints the server's `UrlResponse`  
