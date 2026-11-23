def decomposicao_lu(A):
   

    # Cria uma cópia profunda para não alterar a matriz original diretamente
    A = [linha[:] for linha in A]
    
    m = len(A)
    n = len(A[0])
    
    # Inicialização dos vetores e variáveis
    Pivot = list(range(m))  # Equivalente a Pivot(i) <- i
    PdU = 1.0
    Info = 0
    
    min_dim = min(m, n)
    
    for j in range(min_dim):
        # Escolha do elemento pivô
        p = j
        Amax = abs(A[j][j])
        
        for k in range(j + 1, m):
            if abs(A[k][j]) > Amax:
                Amax = abs(A[k][j])
                p = k
                
        # Troca de linhas, se necessário
        if p != j:
            # Troca a linha j com a linha p
            for k in range(n):
                A[j][k], A[p][k] = A[p][k], A[j][k]
            
            # Atualiza o vetor de pivôs
            Pivot[j], Pivot[p] = Pivot[p], Pivot[j]
            
            # Inverte o sinal de PdU devido à troca de linhas
            PdU = -PdU
            
        PdU = PdU * A[j][j]
        
        # Eliminação de Gauss
        if abs(A[j][j]) != 0:
            r = 1.0 / A[j][j]
            for i in range(j + 1, m):
                Mult = A[i][j] * r
                A[i][j] = Mult  # Armazena o multiplicador (parte L)
                
                for k in range(j + 1, n):
                    A[i][k] = A[i][k] - Mult * A[j][k]
        else:
            if Info == 0:
                Info = j + 1  #retorna a posição baseada em 1 conforme o algoritmo original
                
    return A, Pivot, PdU, Info
