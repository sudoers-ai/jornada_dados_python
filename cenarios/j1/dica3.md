No `except`, faca `qtd_ruins += 1` e `continue`. So soma no faturamento e conta como boa quando a conversao deu certo. Linha curta (sem o campo `valor`) tambem e defeito: `linha['valor']` vem `None`.
