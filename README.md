# Trie básico

Un trie es una estructura de datos en forma de árbol que organiza cadenas caracter por caracter. Cada nodo representa un prefijo compartido y permite recorrer las palabras sin repetir comparaciones. El objetivo principal es acelerar operaciones de búsqueda, ya que cada paso del recorrido consume exactamente un carácter de la cadena consultada.

## Idea general del algoritmo
- Inicia en la raíz vacía.
- Desciende por los nodos siguiendo los caracteres de la palabra.
- Crea nodos cuando un carácter no existe.
- Marca el fin de palabra con un símbolo especial (`END`).

## Pseudocódigo de los métodos principales

### Insertar(palabra)
```
nodo ← raíz
para cada c en palabra:
    si c no está en nodo:
        nodo[c] ← nuevo nodo vacío
    nodo ← nodo[c]
colocar indicador END en nodo
```

### Buscar(palabra)
```
nodo ← raíz
para cada c en palabra:
    si c no está en nodo:
        regresar falso
    nodo ← nodo[c]
regresar verdadero si END está en nodo
```

Estos procedimientos corresponden a las funciones `insertar` y `buscar` del archivo `trie.py`, donde el trie se modela con diccionarios anidados en Python.
