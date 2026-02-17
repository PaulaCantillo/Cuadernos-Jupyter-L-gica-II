def inorder_to_tree(cadena:str):
    conectivos = ['y', 'o','>', '=' ]
    if len cadena == 1:
        assert(cadena not in conectivos), 'Cadena inválida'
        return Letra(cadena)
    elif cadena [0] == '-':
        return Negacion(inorder_to_tree(cadena[1:]))
    elif cadena [0] == "(":
        counter = 0 #contador de paréntesis
        for i in range (1, len(cadena)):
            if cadena [i] == "(":
                counter += 1
            elif cadena[i] == ")":
                counter -=1
            elif cadena [i] in conectivos and counter == 0:
                return Binario(cadnea[1], inorder_to_tree(cadena[1:i]), inorder_to_tree(cadema[i + 1: -1]))
    else:
        raise Exception('Cadena invalida')
        
f = inorder_to_tree('((-py(-p>-q))yq)')
print(f)   
