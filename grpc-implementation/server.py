
import grpc
from concurrent import futures

import citizenship_pb2
import citizenship_pb2_grpc


# Sample citizenship document database
documents = {
    "DOC1001": {
        "full_name": "Ram Bahadur Sharma",
        "date_of_birth": "1995-04-15",
        "address": "Baneshwor",
        "district": "Kathmandu",
        "citizenship_type": "Citizenship by Birth"
    },

    "DOC1002": {
        "full_name": "Sita Kumari Thapa",
        "date_of_birth": "1998-08-20",
        "address": "Lakeside",
        "district": "Kaski",
        "citizenship_type": "Citizenship by Birth"
    },

    "DOC1003": {
        "full_name": "Hari Prasad Adhikari",
        "date_of_birth": "1992-01-10",
        "address": "Bharatpur",
        "district": "Chitwan",
        "citizenship_type": "Citizenship by Birth"
    }
}


# Implement the remote service
class CitizenshipService(
    citizenship_pb2_grpc.CitizenshipServiceServicer
):

    def GetDocument(self, request, context):

        doc_id = request.document_id

        print("Received request:", doc_id)

        # Search document
        if doc_id in documents:

            doc = documents[doc_id]

            print("Document found!")

            return citizenship_pb2.DocumentResponse(
                document_id=doc_id,
                full_name=doc["full_name"],
                date_of_birth=doc["date_of_birth"],
                address=doc["address"],
                district=doc["district"],
                citizenship_type=doc["citizenship_type"],
                found=True,
                message="Document retrieved successfully"
            )

        # Document not found
        return citizenship_pb2.DocumentResponse(
            document_id=doc_id,
            found=False,
            message="Citizenship document not found"
        )


# Start gRPC server
def serve():

    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    citizenship_pb2_grpc.add_CitizenshipServiceServicer_to_server(
        CitizenshipService(), server
    )

    server.add_insecure_port("[::]:50051")

    server.start()

    print("Citizenship gRPC server running on port 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
