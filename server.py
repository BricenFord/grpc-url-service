import grpc
from concurrent import futures

import URL_service_pb2
import URL_service_pb2_grpc

MAX_WORKERS = 5

class UrlCheckServiceServicer(URL_service_pb2_grpc.UrlCheckServiceServicer):
    def SubmitUrl(self, request, context):
        url = request.url
        print(f"[Server] Received URL: {url}")

        if not url:
            return URL_service_pb2.UrlResponse(
                status="error",
                detail="URL was empty."
            )

        if not url.startswith("https://"):
            return URL_service_pb2.UrlResponse(
                status="denied",
                detail="URL must start with https://"
            )

        # Perform action with URL

        return URL_service_pb2.UrlResponse(
            status="received",
            detail="URL accepted successfully."
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(MAX_WORKERS))
    URL_service_pb2_grpc.add_UrlCheckServiceServicer_to_server(
        UrlCheckServiceServicer(), server
    )

    server.add_insecure_port("[::]:50051")
    server.start()

    print("[Server] Running on port 50051...")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
