from jsonrpclib.SimpleJSONRPCServer import SimpleJSONRPCServer

class CrudService:
    def __init__(self):
        self._data = {}
        self._next_id = 1

    def create(self, nome, descricao):
        item_id = self._next_id
        self._data[item_id] = {"id": item_id, "nome": nome, "descricao": descricao}
        self._next_id += 1
        return self._data[item_id]

    def read(self, item_id):
        if item_id in self._data:
            return self._data[item_id]
        raise Exception("Item não encontrado")

    def update(self, item_id, nome, descricao):
        if item_id in self._data:
            self._data[item_id] = {"id": item_id, "nome": nome, "descricao": descricao}
            return self._data[item_id]
        raise Exception("Item não encontrado")

    def delete(self, item_id):
        if item_id in self._data:
            del self._data[item_id]
            return True
        return False

    def list(self):
        return list(self._data.values())


def main():
    server = SimpleJSONRPCServer(("localhost", 8000))
    server.register_instance(CrudService())
    print("Servidor JSON-RPC rodando em http://localhost:8000")
    server.serve_forever()

if __name__ == "__main__":
    main()
