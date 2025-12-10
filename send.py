import sys
import json
from pathlib import Path

import grpc

import URL_service_pb2
import URL_service_pb2_grpc


CONFIG_PATH = Path(__file__).with_name("client_config.json")


def load_config():
    config = {"server": "localhost", "port": 50051}
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            config.update(data)
    except FileNotFoundError:
        pass
    return config


def get_url_from_args():
    if len(sys.argv) < 2:
        print('Usage: python3 send.py --"https://example.com/..."')
        sys.exit(1)

    raw = sys.argv[1].strip()

    if raw.startswith("--"):
        url = raw[2:]
    else:
        url = raw

    url = url.strip()

    if not url:
        print("Empty URL.")
        sys.exit(1)

    return url


def main():
    url = get_url_from_args()
    cfg = load_config()
    target = f'{cfg["server"]}:{cfg["port"]}'

    print(f"[Client] Connecting to {target}...")

    with grpc.insecure_channel(target) as channel:
        try:
            grpc.channel_ready_future(channel).result(timeout=5)
        except grpc.FutureTimeoutError:
            print("[Client] ERROR: Could not connect to server within 5 seconds.")
            sys.exit(1)

        stub = URL_service_pb2_grpc.UrlCheckServiceStub(channel)
        request = URL_service_pb2.UrlRequest(url=url)

        try:
            response = stub.SubmitUrl(request)
        except grpc.RpcError as e:
            print(f"[Client] gRPC error: {e.code().name} - {e.details()}")
            sys.exit(1)

    print("[Client] Server response:")
    print(f"  status: {response.status}")
    print(f"  detail: {response.detail}")


if __name__ == "__main__":
    main()
