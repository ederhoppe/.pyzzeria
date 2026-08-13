# 🍕 .pyzzeria - Pedidos Interactivos por Consola

Este script es un programa interactivo por consola que simula la toma de pedidos en una pizzería virtual (`.pyzzeria`). Solicita los datos del usuario, valida si desea ordenar y recopila las especificaciones del pedido para al final mostrar un resumen detallado y personalizado.

## Conceptos Aplicados

* **Entrada de Datos:** Uso de `input()` para capturar la información del cliente de forma dinámica en tiempo real.
* **Manejo de Cadenas:** Uso del método `.lower()` para homologar la respuesta del usuario a minúsculas.
* **Lógica Condicional:** Implementación de estructuras `if / else` y operadores lógicos (`or`) para controlar el flujo del pedido según la respuesta.
* **Salida Formateada:** Utilización de `f-strings` para combinar variables dinámicas con texto estático en el resumen final.

## Cómo funciona

1. El programa da la bienvenida y solicita el nombre del cliente.
2. Pregunta si desea realizar un pedido y evalúa la respuesta mediante condicionales.
3. Si la respuesta es afirmativa, solicita los detalles de la pizza (tamaño, ingredientes y bebida) y despliega el resumen completo de la orden.
4. Si la respuesta es negativa, muestra un mensaje de despedida invitándolo a volver pronto.
