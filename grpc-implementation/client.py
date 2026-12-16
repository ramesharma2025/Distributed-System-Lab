
import grpc

import citizenship_pb2
import citizenship_pb2_grpc


def run():

    # Establish connection with server
    channel = grpc.insecure_channel("localhost:50051")

    # Create client stub
    stub = citizenship_pb2_grpc.CitizenshipServiceStub(channel)

    # Take document ID from user
    doc_id = input("Enter Citizenship Document ID: ")

    # Create request message
    request = citizenship_pb2.DocumentRequest(
        document_id=doc_id
    )

    try:

        # Call remote procedure
        response = stub.GetDocument(request)

        # Display response
        print("\n----- Citizenship Document Details -----")

        if response.found:

            print("Document ID:", response.document_id)
            print("Full Name:", response.full_name)
            print("Date of Birth:", response.date_of_birth)
            print("Address:", response.address)
            print("District:", response.district)
            print("Citizenship Type:", response.citizenship_type)

        else:

            print(response.message)

    except grpc.RpcError as e:

        print("RPC Error:", e.details())

    finally:

        channel.close()


if __name__ == "__main__":
    run()
