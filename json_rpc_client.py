from jsonrpclib import Server

def main():
    server = Server("http://localhost:8000")

    
    item = server.create("Caneta", "Caneta azul")
    print("Criado:", item)

    
    print("List:", server.list())

    
    print("Read:", server.read(item["id"]))

    
    updated = server.update(item["id"], "Caneta", "Caneta vermelha")
    print("Atualizado:", updated)

    
    ok = server.delete(item["id"])
    print("Deletado?", ok)

    
    print("List depois:", server.list())

if __name__ == "__main__":
    main()
