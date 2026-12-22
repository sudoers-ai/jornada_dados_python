# Deu errado?

> ⬅️ [README principal](../README.md)

## `make: command not found`

No Windows, você provavelmente está no PowerShell — abra o terminal do **Ubuntu** (veja
[docs/windows.md](./windows.md)). No Linux/Mac, instale o `make`.

## `Cannot connect to the Docker daemon`

O Docker não está aberto. No Windows/Mac, abra o Docker Desktop. No Linux, `sudo systemctl start docker`.

## `porta ... está ocupada`

Outro programa usa a porta. Abra o arquivo `.env` e troque a porta indicada por outra (ele mesmo
sugere qual). Depois, `make subir` de novo.

## O `make conferir` reclama que algo não bate

É assim que ele ajuda: a linha com `❌` diz o número que saiu e o esperado. Compare com a regra do
roteiro, corrija o seu arquivo e confira de novo. O comando não mexe no seu trabalho: pode repetir.

## Travei de vez numa etapa

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Para recomeçar a etapa do zero, `make refazer e=N`.

## Quero recomeçar tudo

`make limpar` apaga o banco e os dados (o seu código continua na pasta). Depois, `make subir`.

## Ainda travado

Rode `make diagnostico` e mande a saída para o instrutor.
