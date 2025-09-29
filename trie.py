END = "#"

def insertar(trie, palabra):
    nodo = trie
    for char in palabra:
        if char not in nodo:
            nodo[char] = {}
        nodo = nodo[char]
    nodo[END] = True

def buscar(trie, palabra):
    nodo = trie
    for c in palabra:
        if c not in nodo:
            return False
        nodo = nodo[c]
    return END in nodo

def dfs(trie, prefijo, salida):
    if END in trie:
        salida.append(prefijo)
    for c in sorted(ch for ch in trie.keys() if ch != END):
        dfs(trie[c], prefijo + c, salida)

def main():
    palabras = ["arbol", "arboleda", "arco", "arroz", "ara", "are"]
    consultas = ["ara", "ar", "arbol", "arroz", "areo", "arco", "arcoiris"]

    trie = {}
    for p in palabras:
        insertar(trie, p)

    salida = []
    dfs(trie, "", salida)
    print("=== Recorrido DFS del TRIE ===")
    for palabra in salida:
        print(palabra)

    print("\n=== Resultados de búsqueda ===")
    for q in consultas:
        print(q, "->", "true" if buscar(trie, q) else "false")

if __name__ == "__main__":
    main()