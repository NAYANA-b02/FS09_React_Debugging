import chromadb
from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create a persistent Chroma database
client = chromadb.PersistentClient(path="./chroma_db")

# Create or retrieve the ticket collection
collection = client.get_or_create_collection(
    name="resolved_tickets"
)

# Sample resolved support tickets
resolved_tickets = [
    {
        "id": "T001",
        "title": "Unable to login",
        "description": "Customer cannot log into their account after entering the correct password."
    },
    {
        "id": "T002",
        "title": "Password reset email not received",
        "description": "Customer requested a password reset but did not receive the reset email."
    },
    {
        "id": "T003",
        "title": "Payment failed",
        "description": "Customer's online payment failed even though the bank account was charged."
    },
    {
        "id": "T004",
        "title": "Refund not received",
        "description": "Customer has not received the refund after cancelling an order."
    },
    {
        "id": "T005",
        "title": "Application crashes",
        "description": "Mobile application closes unexpectedly when the customer opens the dashboard."
    },
    {
        "id": "T006",
        "title": "Order delivery delayed",
        "description": "Customer's order has not arrived by the expected delivery date."
    },
    {
        "id": "T007",
        "title": "Incorrect product delivered",
        "description": "Customer received a different product from the one ordered."
    },
    {
        "id": "T008",
        "title": "Unable to upload document",
        "description": "Customer receives an error when uploading a document to their account."
    },
    {
        "id": "T009",
        "title": "Account locked",
        "description": "Customer account was locked after multiple unsuccessful login attempts."
    },
    {
        "id": "T010",
        "title": "Duplicate payment",
        "description": "Customer was charged twice for a single purchase."
    }
]


def create_embeddings():
    existing_ids = set(collection.get()["ids"])

    new_tickets = [
        ticket for ticket in resolved_tickets
        if ticket["id"] not in existing_ids
    ]

    if not new_tickets:
        print("All resolved tickets already have embeddings.")
        return

    documents = [
        ticket["title"] + ". " + ticket["description"]
        for ticket in new_tickets
    ]

    embeddings = model.encode(documents).tolist()

    collection.add(
        ids=[ticket["id"] for ticket in new_tickets],
        documents=documents,
        embeddings=embeddings,
        metadatas=[
            {
                "title": ticket["title"],
                "status": "Resolved"
            }
            for ticket in new_tickets
        ]
    )

    print("Resolved tickets:", len(resolved_tickets))
    print("New embeddings created:", len(new_tickets))
    print("Total tickets in knowledge base:", collection.count())


if __name__ == "__main__":
    create_embeddings()