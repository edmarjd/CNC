import numpy as np

try:
    from scipy import stats
except ImportError: 
    stats = None

# 1. Regressão linear simples "sem erro" (solução fechada)

def regressao_simples_sem_erro(x, y, verbose=False):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    media_x = x.mean()
    media_y = y.mean()
    dx = x - media_x                  
    dy = y - media_y                  
    sxy = np.sum(dx * dy)            
    sxx = np.sum(dx ** 2)             
    b1 = sxy / sxx
    b0 = media_y - b1 * media_x

    if verbose:
        print(f"Média de X = {media_x:g} | Média de Y = {media_y:g}")
        print(f"Σ(Xi-X̄)(Yi-Ȳ) = {sxy:g} | Σ(Xi-X̄)² = {sxx:g}")
        print(f"B1 = {b1:g} | B0 = {b0:g}")
    return b0, b1

# 2. Regressão linear simples "com erro" (gradiente descendente + ANOVA)

def regressao_simples_com_erro(x, y, alpha=0.01, iteracoes=20000, tol=1e-12, b0=0.0, b1=0.0):
  
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    for _ in range(iteracoes):
        erro = y - (b0 + b1 * x)
        grad_b0 = -2 * np.sum(erro)
        grad_b1 = -2 * np.sum(x * erro)
        novo_b0 = b0 - alpha * grad_b0
        novo_b1 = b1 - alpha * grad_b1
        convergiu = abs(novo_b0 - b0) < tol and abs(novo_b1 - b1) < tol
        b0, b1 = novo_b0, novo_b1
        if convergiu:
            break

    y_prev = b0 + b1 * x
    erros = y - y_prev                 
    resultado = {
        "b0": b0,
        "b1": b1,
        "y_previsto": y_prev,
        "erros": erros,
        "anova": anova_simples(y, y_prev),
    }
    return resultado


def anova_simples(y, y_prev, alfa=0.05):
   
    y = np.asarray(y, dtype=float)
    y_prev = np.asarray(y_prev, dtype=float)
    n = len(y)

    sqt = np.sum((y - y.mean()) ** 2)     
    sqr = np.sum((y - y_prev) ** 2)        
    sqreg = sqt - sqr                      

    gl_reg = 1                             
    gl_res = n - 2                       
    qm_reg = sqreg / gl_reg
    qm_res = sqr / gl_res
    f = qm_reg / qm_res if qm_res > 0 else np.inf
    r2 = sqreg / sqt

    f_tab = stats.f.ppf(1 - alfa, gl_reg, gl_res) if stats else None
    return {
        "SQT": sqt, "SQReg": sqreg, "SQR": sqr,
        "GL_reg": gl_reg, "GL_res": gl_res,
        "QM_reg": qm_reg, "QM_res": qm_res,
        "F": f, "F_tabelado": f_tab,
        "R2": r2,
        "rejeita_H0": (f > f_tab) if f_tab is not None else None,
    }

# 3. Regressão linear composta (múltipla) - equação normal
def regressao_composta(X, y):

    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float).reshape(-1, 1)
    if X.ndim == 1:
        X = X.reshape(-1, 1)

    X_ = np.hstack([np.ones((X.shape[0], 1)), X])   # coluna de 1s (intercepto)
    XtX = X_.T @ X_
    XtY = X_.T @ y
    beta = np.linalg.inv(XtX) @ XtY
    return beta.ravel()


def prever(beta, X):
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X.reshape(1, -1)
    return beta[0] + X @ beta[1:]
