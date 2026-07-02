# 🚀 Guía de Levantamiento del Proyecto

## Gestor Financiero Personal - Calculadora Financiera

---

## Requisitos Previos

- **Python 3.10+** instalado en tu máquina
- **Git** (para clonar el repositorio)
- Un navegador web moderno (Chrome, Firefox, Edge)
- Un editor de código (recomendado: Kiro IDE)

---

## Paso 1: Clonar el Repositorio

```bash
git clone https://github.com/Sebastiandiazgav/kiro.git
cd kiro
```

---

## Paso 2: Crear el Entorno Virtual

```bash
python -m venv venv
```

---

## Paso 3: Activar el Entorno Virtual

**Windows (CMD):**
```bash
venv\Scripts\activate
```

**Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

> Sabrás que está activo cuando veas `(venv)` al inicio de tu línea de comando.

---

## Paso 4: Instalar Dependencias

```bash
pip install -r requirements.txt
```

Esto instalará: FastAPI, Uvicorn, Pydantic, Streamlit, Requests y Plotly.

---

## Paso 5: Levantar el Backend (Terminal 1)

Abre una terminal, activa el entorno virtual y ejecuta:

```bash
python run_backend.py
```

Deberías ver:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**Verificar:** Abre http://localhost:8000/docs en tu navegador. Deberías ver la documentación interactiva de la API (Swagger UI).

---

## Paso 6: Levantar el Frontend (Terminal 2)

Abre **otra terminal**, activa el entorno virtual y ejecuta:

```bash
python run_frontend.py
```

Deberías ver:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

**Verificar:** Abre http://localhost:8501 en tu navegador. Deberías ver el Gestor Financiero con la sidebar de navegación.

---

## Resumen de URLs

| Servicio | URL |
|----------|-----|
| Frontend (Streamlit) | http://localhost:8501 |
| Backend API | http://localhost:8000 |
| Documentación API (Swagger) | http://localhost:8000/docs |
| Health Check | http://localhost:8000/health |

---

## Estructura del Proyecto

```
gestor-financiero/
├── backend/
│   ├── main.py              # Punto de entrada FastAPI
│   ├── routers/             # Endpoints de la API
│   │   ├── transactions.py  # CRUD transacciones
│   │   ├── categories.py    # CRUD categorías
│   │   ├── budgets.py       # Presupuestos
│   │   ├── goals.py         # Metas de ahorro
│   │   └── calculator.py    # Calculadora financiera
│   ├── models/
│   │   └── schemas.py       # Modelos Pydantic
│   ├── services/            # Lógica de negocio
│   │   ├── transaction_service.py
│   │   ├── budget_service.py
│   │   ├── goal_service.py
│   │   └── calculator_service.py
│   ├── storage/
│   │   └── json_storage.py  # Lectura/escritura JSON
│   └── data/                # Archivos de datos (JSON)
├── frontend/
│   ├── app.py               # App principal Streamlit
│   ├── pages/               # Páginas de la UI
│   │   ├── dashboard.py     # Dashboard con gráficos
│   │   ├── transactions.py  # Gestión de transacciones
│   │   ├── budgets.py       # Presupuestos
│   │   ├── goals.py         # Metas de ahorro
│   │   ├── calculator.py    # Calculadora financiera
│   │   └── export.py        # Exportar CSV
│   └── utils/
│       └── api_client.py    # Cliente HTTP para la API
├── requirements.txt
├── run_backend.py
└── run_frontend.py
```

---

## Solución de Problemas

### "No se puede conectar al backend"
- Verifica que el backend esté corriendo en la Terminal 1
- Asegúrate de que el puerto 8000 no esté en uso por otra aplicación

### "ModuleNotFoundError"
- Verifica que activaste el entorno virtual
- Ejecuta `pip install -r requirements.txt` nuevamente

### "El puerto ya está en uso"
- Cierra la aplicación que usa el puerto o cambia el puerto en `run_backend.py` (variable `port`)

### "No veo datos en el dashboard"
- Es normal si acabas de levantar el proyecto. Primero ve a Transacciones y agrega algunos registros.

---

## Flujo de Uso Recomendado

1. **Transacciones** → Agrega ingresos y gastos
2. **Presupuestos** → Define límites mensuales por categoría
3. **Dashboard** → Visualiza tus finanzas con gráficos
4. **Metas** → Crea objetivos de ahorro y haz contribuciones
5. **Calculadora** → Simula inversiones, ahorros y deudas
6. **Exportar** → Descarga tus datos en CSV
