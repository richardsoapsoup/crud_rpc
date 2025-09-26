import xmlrpc.client

def main():
    server = xmlrpc.client.ServerProxy("http://localhost:8001")

    
    item = server.create("Lápis", "Lápis HB")
    print("Criado:", item)

    
    print("List:", server.list())

    
    print("Read:", server.read(item["id"]))

    
    updated = server.update(item["id"], "Lápis", "Lápis 2B")
    print("Atualizado:", updated)

    
    ok = server.delete(item["id"])
    print("Deletado?", ok)

    
    print("List depois:", server.list())

if __name__ == "__main__":
    main()
