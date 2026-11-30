# Products of Array Except Self

**Problema:** dado `nums`, devolver um array onde cada posição `i` é o produto de **todos os outros** elementos, sem usar divisão.

**Exemplo:**
```
nums = [1, 2, 4, 6]
→ [48, 24, 12, 8]      porque 48 = 2·4·6,  24 = 1·4·6,  12 = 1·2·6,  8 = 1·2·4
```

---

## Estratégia: Prefixo × Sufixo

O produto "de todo mundo menos eu" se divide em duas metades: **tudo que está à minha esquerda** × **tudo que está à minha direita**.

```
            esquerda     eu    direita
nums =    [ 1    2   |   4   |   6 ]
                 ↓               ↓
              1·2 = 2   ×     6 = 6     →  resposta[2] = 12
```

Então você monta dois arrays: `l_rray[i]` = produto de tudo **antes** de `i` (prefixo), `r_rray[i]` = produto de tudo **depois** de `i` (sufixo). A resposta é um multiplicado pelo outro, posição a posição.

```python
l_multi = 1                      # produto acumulado vindo da esquerda
r_multi = 1                      # produto acumulado vindo da direita
n = len(nums)

r_rray = [0] * n                 # pré-aloca: vai ser preenchido de trás pra frente
l_rray = [0] * n

for i in range(n):
    j = -i - 1                   # espelho de i: -1, -2, -3... → anda da direita pra esquerda
    l_rray[i] = l_multi          # grava ANTES de multiplicar → nums[i] fica de fora
    r_rray[j] = r_multi          # idem pro lado direito → nums[j] fica de fora

    l_multi *= nums[i]           # só agora o elemento entra no acumulado
    r_multi *= nums[j]

return [l * r for l, r in zip(l_rray, r_rray)]
```

Estado final pra `nums = [1, 2, 4, 6]`:
```
nums   = [ 1,  2,  4,  6]
l_rray = [ 1,  1,  2,  8]     ← produto de tudo à esquerda   (o 1 do começo = "ninguém")
r_rray = [48, 24,  6,  1]     ← produto de tudo à direita    (o 1 do fim    = "ninguém")
          ×   ×   ×   ×
result = [48, 24, 12,  8]
```

### Os dois arrays sendo preenchidos ao mesmo tempo

Um único loop, duas frentes: `i` anda da esquerda pra direita enchendo `l_rray`, e `j` anda da direita pra esquerda enchendo `r_rray`. Cada valor gravado é o acumulado **antes** de incluir o elemento atual.

```
nums = [1, 2, 4, 6]

        grava                     depois multiplica       arrays
i=0 j=-1  l_rray[0]=1  r_rray[3]=1   l=1·1=1   r=1·6=6     L=[1,_,_,_]  R=[_,_,_,1]
i=1 j=-2  l_rray[1]=1  r_rray[2]=6   l=1·2=2   r=6·4=24    L=[1,1,_,_]  R=[_,_,6,1]
i=2 j=-3  l_rray[2]=2  r_rray[1]=24  l=2·4=8   r=24·2=48   L=[1,1,2,_]  R=[_,24,6,1]
i=3 j=-4  l_rray[3]=8  r_rray[0]=48  l=8·6=48  r=48·1=48   L=[1,1,2,8]  R=[48,24,6,1]
```

Repara que no fim `l_multi = r_multi = 48` = produto total — mas esse valor **nunca é gravado**, porque o loop acaba antes. É exatamente o "eu incluso" que a gente quer evitar.

**Por que não dividir?** `produto_total // nums[i]` parece mais simples, mas quebra com zero (e o enunciado proíbe):
```python
48 // 2          # 24      ← funciona sem zero...
0 // 0           # ZeroDivisionError: integer division or modulo by zero  ← ...nums=[-1,0,1,2,3]
```
Prefixo × sufixo nunca divide, então zero não é problema (ver trace com zero abaixo).

---

## Conceito: Prefix / Suffix (acumulado de cada lado)

**Prefix sum / prefix product**: um array onde a posição `i` guarda o resultado acumulado de tudo que veio antes. Ele transforma "calcular de novo o agregado de um pedaço" (O(n) cada vez) numa consulta O(1) a um valor já pronto.

O **suffix** é o mesmo, vindo do outro lado. Juntando os dois, você responde *"o agregado de todo mundo menos a posição i"* — que é o molde desse problema.

```python
nums = [1, 2, 4, 6]

# força bruta: pra cada i, multiplica todos os outros → O(n) por posição, O(n²) total
# prefixo/sufixo: uma passada de cada lado → cada resposta é l_rray[i] * r_rray[i], O(1)
```

Duas variações do prefixo que confundem:

| Tipo | `pref[i]` contém | Pra `[1, 2, 4, 6]` | Usado quando |
|---|---|---|---|
| **inclusivo** | `nums[0..i]` (inclui `i`) | `[1, 2, 8, 48]` | soma de intervalo `[a, b]` |
| **exclusivo** | `nums[0..i-1]` (exclui `i`) | `[1, 1, 2, 8]` | "todo mundo menos eu" ← **esse problema** |

A diferença no código é só a **ordem de duas linhas** — gravar antes ou depois de multiplicar:
```python
# exclusivo (o do problema): grava, depois multiplica
l = 1; L = []
for x in [1, 2, 4, 6]: L.append(l); l *= x
L                         # [1, 1, 2, 8]

# inclusivo: multiplica, depois grava
l = 1; L = []
for x in [1, 2, 4, 6]: l *= x; L.append(l)
L                         # [1, 2, 8, 48]  ← errado aqui: cada posição já inclui ela mesma
```

O **valor inicial `1`** é o elemento neutro da multiplicação (`x · 1 = x`) — representa "ninguém à esquerda". Numa soma de prefixo seria `0`.

| A pergunta | Estrutura | Problema |
|---|---|---|
| "já vi esse valor antes?" | `set` de visitados | Contains Duplicate |
| "quantas vezes aparece?" | `dict` contador | Is Anagram |
| "em que índice está?" | `dict` valor → índice | Two Sum |
| "quem tem a mesma assinatura?" | `dict` chave → lista | Group Anagrams |
| "o que tem antes e depois de mim?" | array prefixo × sufixo | **Products Except Self** |

Duas passadas lineares (aqui fundidas num loop só) → **O(n)** de tempo, **O(n)** de espaço pros dois arrays auxiliares — contra O(n²) da força bruta.

---

## As linhas-chave

```python
j = -i - 1
l_rray[i] = l_multi
r_rray[j] = r_multi
```

| Parte | O que faz |
|---|---|
| `j = -i - 1` | índice negativo espelhado: quando `i` está no começo, `j` está no fim |
| `l_rray[i] = l_multi` | grava o acumulado **sem** `nums[i]` (ainda não multiplicou) |
| `r_rray[j] = r_multi` | grava o acumulado da direita **sem** `nums[j]` |
| `zip(l_rray, r_rray)` | junta esquerda e direita da **mesma posição** |

### `j = -i - 1` é o índice espelhado

Índice negativo em Python conta do fim: `-1` é o último, `-n` é o primeiro. O `-1` extra é porque o negativo começa em `-1`, não em `-0`:

```python
n = 4
# i  →  j = -i-1  →  equivale a n + j
# 0  →  -1        →  3
# 1  →  -2        →  2
# 2  →  -3        →  1
# 3  →  -4        →  0

[10, 20, 30, 40][-1]     # 40  ← último
[10, 20, 30, 40][-4]     # 10  ← primeiro
[10, 20, 30, 40][-0]     # 10  ← pegadinha: -0 é 0, o PRIMEIRO, não o último
```

Por isso `j = -i` não serviria: em `i=0` daria `j=0` e o lado direito começaria pelo elemento errado.

### Gravar antes de multiplicar é o que exclui o "eu"

Se trocar a ordem das linhas, cada posição passa a incluir o próprio elemento:
```
nums = [1, 2, 4, 6]

ordem certa (grava → multiplica):   l_rray = [1, 1, 2, 8]    → resultado [48, 24, 12, 8]
ordem trocada (multiplica → grava): l_rray = [1, 2, 8, 48]   → resultado errado
```

### `zip` casa a mesma posição

```python
list(zip([1, 1, 2, 8], [48, 24, 6, 1]))
# [(1, 48), (1, 24), (2, 6), (8, 1)]
#    ↑ esquerda e direita do índice 0, depois do 1, ...
```

### Trace com zero (o caso que a divisão quebra)

```
nums = [-1, 0, 1, 2, 3]

i=0 j=-1  L[0]=1   R[4]=1   l=-1  r=3
i=1 j=-2  L[1]=-1  R[3]=3   l=0   r=6     ← l zera ao passar pelo 0
i=2 j=-3  L[2]=0   R[2]=6   l=0   r=6
i=3 j=-4  L[3]=0   R[1]=6   l=0   r=0     ← r zera ao passar pelo 0
i=4 j=-5  L[4]=0   R[0]=0   l=0   r=0

L = [ 1, -1, 0, 0, 0]
R = [ 0,  6, 6, 3, 1]
  → [ 0, -6, 0, 0, 0]
```

Só a posição do zero (índice 1) recebe resultado diferente de zero: ela é a única que **não tem o 0 nem à esquerda nem à direita** → `-1 × 6 = -6`. Todas as outras têm o zero de um dos lados.

---

## Intuição rápida

> "Todo mundo menos eu" = (tudo à minha esquerda) × (tudo à minha direita).
> Acumula de cada ponta e grava **antes** de multiplicar — assim eu nunca entro na conta.
