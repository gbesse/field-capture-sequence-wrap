# field-capture-sequence-wrap

## Français

Repérer les sauts de séquence au passage du modulo.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m field_capture_sequence_wrap examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Repérer les sauts de séquence au passage du modulo

### Limites

Analyse locale sur entrées fournies et bornées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Find sequence gaps across a modulo boundary.

Synthetic data; no network access or secret required.

```sh
python -m field_capture_sequence_wrap examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Find sequence gaps across a modulo boundary

### Limits

Local analysis on bounded supplied inputs.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Detectar saltos de secuencia al cruzar el módulo.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m field_capture_sequence_wrap examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Detectar saltos de secuencia al cruzar el módulo

### Límites

Análisis local con entradas proporcionadas y acotadas.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://github.com/huggingface/lerobot
