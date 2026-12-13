# Mini Projects

Small Python command-line examples generated with NVIDIA's MiniMax model and
reviewed with local tests. Each project uses only the Python standard library.

## Calculator

```sh
cd calculator
python3 -m unittest -v
python3 main.py 8 / 2
```

## Todo list

```sh
cd todo
python3 -m unittest -v
python3 main.py add "Read a book"
python3 main.py list
python3 main.py done 1
```

The todo app stores data in `tasks.json` by default. Pass `--file PATH` to use
another file.

## Quiz

```sh
cd quiz
python3 -m unittest -v
python3 main.py
```

## Word counter

```sh
cd groq-word-counter
python3 -m unittest -v
python3 main.py "Hello world"
```
