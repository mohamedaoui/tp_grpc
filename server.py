import grpc
from concurrent import futures
import todo_pb2
import todo_pb2_grpc

class TodoServicer(todo_pb2_grpc.TodoServicer):
    def __init__(self):
        self.db = []
        self.current_id = 1

    def create(self, request, context):
     if not request.text.strip():
        context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
        context.set_details('Le texte ne peut pas être vide')
        return todo_pb2.Item()
    
     new_item = todo_pb2.Item(id=self.current_id, text=request.text)
     self.db.append(new_item)
     self.current_id += 1
     return new_item

    def readAll(self, request, context):
        return todo_pb2.Items(items=self.db)

    def update(self, request, context):
        for i, item in enumerate(self.db):
            if item.id == request.id:
                self.db[i].text = request.text
                return self.db[i]
        context.set_code(grpc.StatusCode.NOT_FOUND)
        context.set_details('Item non trouvé')
        return todo_pb2.Item()
    
    def delete(self, request, context):
     for i, item in enumerate(self.db):
        if item.id == request.id:
            self.db.pop(i)
            return todo_pb2.Empty()
     context.set_code(grpc.StatusCode.NOT_FOUND)
     context.set_details('Item non trouvé')
     return todo_pb2.Empty()

def serve():    
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    todo_pb2_grpc.add_TodoServicer_to_server(TodoServicer(), server)
    server.add_insecure_port('[::]:50051')
    print('Serveur gRPC démarré sur le port 50051')
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()