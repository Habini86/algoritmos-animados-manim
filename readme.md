# Visualização de Algoritmos e Estruturas de Dados com Manim

Este projeto tem como objetivo auxiliar estudantes e interessados em programação a compreender, de forma prática e visual, o funcionamento de diversos algoritmos e estruturas de dados. Utilizando o Manim, um motor de animações matemáticas, foram criadas animações que mostram passo a passo como cada algoritmo opera internamente.

## O que você encontra neste projeto

- Animações didáticas de algoritmos de ordenação, busca, listas, filas, pilhas, árvores binárias, árvores balanceadas, grafos e outros temas fundamentais da ciência da computação.
- Cada algoritmo é apresentado de forma visual, facilitando o entendimento do seu funcionamento e das etapas envolvidas.
- Os códigos das animações estão organizados em pastas temáticas, separando por tipo de estrutura ou algoritmo.

## Recomendações

Para melhor compreensão, recomenda-se assistir aos vídeos na ordem dos temas, começando pelos algoritmos mais simples até os mais avançados. Você pode acessar todos os vídeos em [Videos](Videos) ou diretamente pelos grupos:

- [Algoritmos de Ordenação](Videos/algoritmo_de_ordenacao)
- [Listas](Videos/listas)
- [Árvores Binárias](Videos/arvores_binarias)
- [Estruturas de Dados](Videos/estruturas_de_dados)
- [Grafos](Videos/grafos)
- [Pesquisa](Videos/pesquisa)

## Como executar o projeto

Para executar as animações em sua própria máquina, siga os passos abaixo:

1. Instale o Manim em seu computador. Recomenda-se utilizar o comando:
   ```
   pip install manim
   ```
2. Escolha o arquivo Python da animação que deseja executar, dentro da pasta correspondente ao tema.
3. Utilize o comando abaixo para gerar o vídeo em alta qualidade (1080p), substituindo `arquivo.py` pelo nome do arquivo e `NomeDaCena` pelo nome da cena desejada:
   ```
   manim -qh arquivo.py NomeDaCena
   ```
   Por exemplo, para executar a animação do Bubble Sort:
   ```
   manim -qh algoritmo_de_ordenacao/bubble_sort.py BubbleSortScene
   ```
4. O vídeo gerado estará disponível na pasta de saída padrão do Manim.

## Sobre o projeto

Este trabalho foi desenvolvido como Trabalho de Conclusão de Curso, com o objetivo de tornar o estudo de algoritmos mais acessível e intuitivo por meio de recursos visuais.