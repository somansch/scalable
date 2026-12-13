---
title: "Opciones"
description: "El intervalo de actualización, eliminar lo que Scalable ya no lista, iniciar sesión de nuevo y los IDs de las cuentas de ahorro diario."
---

La rueda dentada de la página de la integración:

- **Ajustes** - el intervalo de actualización en minutos, de 5 a 1440, 15 de forma predeterminada; y **Eliminar lo que Scalable ya no lista**. Activado, una posición vendida, una entrada quitada de la watchlist, una alerta de precio borrada y un producto de ahorro desaparecido - un depósito a plazo fijo vencido, una cuenta de ahorro o una línea de crédito cerradas - se eliminan de Home Assistant con la próxima actualización - los dispositivos, las entidades, el historial registrado para ellos y sus estadísticas a largo plazo. Desactivado, que es lo predeterminado, permanecen y aparecen como *no disponibles*.
- **Iniciar sesión de nuevo en Scalable** - por ejemplo, tras cambiar el nivel de acceso en Scalable.

**IDs de las cuentas de ahorro diario.** Antes Scalable nombraba sus cuentas de ahorro y se negaba a elegir una. Desde finales de octubre de 2026 elige por sí misma la cuenta personal y rechaza las demás - la cuenta junior de un hijo, por ejemplo - incluso por su ID («not accessible»). Los IDs que escribas aquí, separados por comas, se consultan en cada actualización igual que los encontrados, y sus cuentas entran por sí solas en cuanto Scalable vuelva a ofrecerlas. Un ID figura en el registro de depuración de la integración, de un rechazo anterior.
