# RecargaYa S.A.S.

## Instalación

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Ejecutar tests unitarios

```bash
pytest tests/ -v
```

## Ejecutar tests con cobertura

```bash
pytest tests/ --cov=recargaya --cov-report=term-missing
```

## Ejecutar escenarios BDD

```bash
python -m behave
```

## Levantar la API

```bash
uvicorn recargaya.api:app --reload --port 8000
```

## Ejecutar pruebas de rendimiento con Locust

Con la API corriendo en otra terminal:

```bash
locust -f locustfile.py --headless --users 30 --spawn-rate 5 --run-time 60s --host http://localhost:8000
```

Verificar que la columna `p95` sea menor a 300ms en la tabla de resultados.
