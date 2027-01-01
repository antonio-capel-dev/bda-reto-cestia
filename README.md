# Cestia · Observabilidad de una tienda

Reto académico de ingeniería de datos en Python. Partí de la plantilla y los tests preparados por el profesor [Ricardo Guzmán Velasco](https://github.com/RicardoGuzmanVelasco). Mi entrega instrumenta una tienda simulada y conserva el [enunciado original](docs/ENUNCIADO.md) y su [resumen en castellano](LEEME.md).

## Problema

La tienda registraba los pedidos, pero no los pasos anteriores ni los errores que hacían que algunos clientes abandonaran la compra. El reto consistía en identificar esos pasos, encontrar el origen de los fallos y preparar una alerta ante un incidente en los pagos.

## Mi aportación

- Instrumenté las operaciones de compra en [`shop/store.py`](shop/store.py), desde la apertura de la aplicación hasta el pago. Los eventos respetan el [plan de medición](TRACKING_PLAN.md) y usan el identificador de cliente, el dispositivo y la versión; no añaden nombres, correos ni tarjetas.
- Conecté Umami y Axiom mediante una clase abstracta `Observability`, dos adaptadores y una factoría en [`shop/observability.py`](shop/observability.py). La tienda recibe la implementación sin depender de un proveedor concreto.
- Analicé el embudo de compra y los fallos de pago. La simulación identificó Bizum y el motivo `timeout`. También registré un `KeyError` de cupones localizado principalmente en Android ([respuestas de la práctica](answers.json)).
- Normalicé los códigos de cupón con `strip().upper()` y usé `COUPONS.get()`. Un código inexistente queda como `coupon_rejected`, no como una excepción.
- Documenté una alerta de pagos fallidos en Axiom: superior al 30 % en una ventana de 5 minutos ([configuración y justificación](ALERTS.md)).

El simulador, el catálogo base y los tests son parte de la plantilla del curso. Los cambios de instrumentación y la resolución de los retos están en mis commits [de conexión inicial](https://github.com/antonio-capel-dev/bda-reto-cestia/commit/f91367cc5633502b3a10d2f254b1d4ada6218c64) y [de instrumentación y alertas](https://github.com/antonio-capel-dev/bda-reto-cestia/commit/ad8e5ea63ed9e813aeba3c2b672249ba35f511ce). Utilicé asistentes de IA como apoyo al desarrollo y a la revisión.

## Evidencias de la práctica

**Panel de la simulación:** [abrir captura](evidence/3-dashboard.jpg)

![Panel de observabilidad de Cestia](evidence/3-dashboard.jpg)

**Alerta en Axiom:** [abrir captura](evidence/6-alert.png)

![Evidencia de la alerta de pagos fallidos](evidence/6-alert.png)

## Cómo ejecutarlo

Se requiere Python 3.10 o posterior (anotaciones de tipo con `|`) y, para los comandos `make`, GNU Make.

```bash
git clone https://github.com/antonio-capel-dev/bda-reto-cestia.git
cd bda-reto-cestia
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
```

En Windows, activa el entorno con `.venv\Scripts\Activate.ps1`. Los tests del profesor sustituyen el servicio por un registrador de eventos, o simulan fallos de conexión; no requieren credenciales reales. Los tests también verifican que estén presentes ciertas evidencias.

Para enviar tráfico **simulado** a tu propia cuenta de observabilidad:

1. Copia `.env.example` a `.env`.
2. Introduce tus propias credenciales y selecciona `OBSERVABILITY_SERVICE=Umami` o `OBSERVABILITY_SERVICE=Axiom`. Nunca subas `.env` al repositorio.
3. Ejecuta los comandos de la práctica:

```bash
make ping      # evento y error de prueba
make traffic   # simulación de 200 clientes
make incident  # simula una caída de Bizum
```

El último comando puede activar alertas en tu cuenta si las has configurado. No se conecta a una tienda real: el tráfico y los resultados pertenecen al ejercicio.

## Decisión técnica

Separar los adaptadores del negocio permite sustituir Umami por Axiom configurando el proveedor, sin reescribir `Shop`. La inyección de dependencias permite pasar un registrador a los tests.

**Tecnologías:** Python, requests, pytest, API HTTP de Umami y Axiom.
