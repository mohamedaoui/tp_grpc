import grpc
import todo_pb2
import todo_pb2_grpc

def run():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = todo_pb2_grpc.TodoStub(channel)
        
        # Test de création
        print("--- Appel de la méthode create ---")
        res1 = stub.create(todo_pb2.Item(text="Réviser le protocole gRPC"))
        print(f"Item créé avec l'ID : {res1.id}")
        try:
            stub.create(todo_pb2.Item(text=""))  # Texte vide
        except grpc.RpcError as e:
            print(f"Erreur gRPC: {e.code()} - {e.details()}")
        res2 = stub.create(todo_pb2.Item(text="Finaliser le TP Python"))
        print(f"Item créé avec l'ID : {res2.id}")
        
        # Test de lecture
        print("\n--- Appel de la méthode readAll ---")
        response = stub.readAll(todo_pb2.Empty())
        for item in response.items:
            print(f"ID: {item.id}, Texte: {item.text}")

        # Test de mise à jour
        print("\n--- Test de mise à jour ---")
        try:
            updated = stub.update(todo_pb2.Item(id=1, text="Réviser gRPC (mis à jour)"))
            print(f"Item mis à jour : ID {updated.id}, Texte: {updated.text}")
        except grpc.RpcError as e:
            print(f"Erreur lors de la mise à jour: {e.code()} - {e.details()}")

        # Test de suppression
        print("\n--- Test de suppression ---")
        stub.delete(todo_pb2.ItemId(id=1))
        print("Item ID 1 supprimé")    

if __name__ == '__main__':
    run()