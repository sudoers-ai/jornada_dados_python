O problema esta no `fetchall()`: ele traz os 3 mil eventos para a memoria de uma vez. Voce precisa ler em pedacos. Pense em ler so 500 linhas por vez do banco, somar, e so entao ler as proximas 500.
