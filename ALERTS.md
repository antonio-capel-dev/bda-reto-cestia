# Alerts

Status: done with my second service
Service: Axiom

## The alert

- Condition (what does the alert watch?): Porcentaje de pagos fallidos sobre el total de pagos (`100.0 * countif(event == "payment_failed") / count()`) en el dataset `cestia-logs`.
- Threshold and time window: Mayor de `30 %` (`> 30`) en una ventana de `5m` (evaluado cada `1m`).
- Who gets the alert, and how (email, Slack…): Email a `antonio.capel.dev@gmail.com` mediante el Notifier de Axiom.
- Why this threshold (no alert on a normal day): En un día normal los fallos rondan el `19,48 %`; el `30 %` evita falsas alarmas pero salta cuando cae Bizum (en el incidente subió por encima del umbral y disparó la alerta).

## Alerts in the paid plan

- The cheapest plan with alerts, and its price: Umami Cloud Pro cuesta $20/mes; no incluye alertas nativas por umbral de eventos (solo avisos de límite de presupuesto).
- How you make the alert in that plan (short steps, from the documentation): Consultar periódicamente la API de Umami desde un script/cron externo y enviar el aviso por email o webhook si supera el umbral.
