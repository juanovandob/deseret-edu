# Deseret Edu --- Requisitos del módulo de Caja

**Estado:** Borrador para revisión\
**Fecha:** 8 de diciembre de 2026\
**Proyecto:** Deseret Edu

## 1. Objetivo

El módulo de Caja permitirá controlar el dinero recibido por el colegio
mediante los pagos registrados en Deseret Edu, mantener la trazabilidad
de las operaciones y realizar cierres diarios.

La operación habitual de la institución está a cargo de una persona de
Administración que recibe y registra los pagos. Los permisos de Caja
también estarán disponibles para Dirección, que cuenta con todos los
permisos de Administración además de sus facultades de supervisión. No
se requiere implementar múltiples cajas, sucursales ni turnos de
cajeros.

## 2. Alcance de la primera versión

El módulo contemplará:

-   Una única caja institucional.
-   Apertura y cierre de caja por jornada.
-   Registro del saldo inicial de efectivo.
-   Registro de pagos recibidos en efectivo.
-   Registro separado de pagos realizados mediante transferencia
    bancaria.
-   Cálculo del efectivo esperado al cierre.
-   Registro del efectivo contado.
-   Identificación de diferencias entre el efectivo esperado y el
    contado.
-   Consulta del historial de aperturas, movimientos y cierres.
-   Trazabilidad del usuario que registra cada operación.
-   Operación y consulta de Caja por Administración y Dirección, con
    trazabilidad individual de cada operación.

## 3. Responsables y permisos

### Administración

-   Es responsable de registrar los pagos.
-   Realiza la apertura de caja.
-   Registra el saldo inicial de efectivo.
-   Registra los movimientos correspondientes a los pagos recibidos.
-   Realiza el cierre de caja.
-   Registra el efectivo contado al cierre.
-   Puede consultar los movimientos necesarios para sus funciones.

### Dirección

-   Tiene todos los permisos de Administración en Caja, incluidos el
    registro de pagos, la apertura y el cierre, y el registro del saldo
    inicial y del efectivo contado.
-   Además, puede consultar los movimientos y cierres de caja.
-   Puede revisar las diferencias identificadas en los cierres.
-   Las operaciones deben conservar la identificación de quien las
    registró.

### Consideración de alcance

La primera versión tendrá una sola caja institucional y un flujo
operativo sencillo. No se implementarán cajas independientes por
usuario, múltiples sucursales ni administración de turnos de cajeros.

Aunque exista una sola caja, cada operación conservará el usuario
responsable y su fecha y hora de registro.

## 4. Métodos de pago

La primera versión contempla dos métodos:

### 4.1 Efectivo

-   El pago se registra en el sistema.
-   El importe recibido incrementa el efectivo esperado de la caja
    correspondiente a la jornada.
-   El pago queda relacionado con el alumno, el registro de pago y los
    cargos a los que se aplicó.

### 4.2 Transferencia bancaria

-   El pago se registra en el sistema.
-   Se conserva separado del efectivo físico.
-   Se registra la información de referencia disponible, como banco,
    cuenta receptora y número de referencia.
-   La transferencia no incrementa el efectivo esperado de caja.

La estructura debe permitir incorporar otros métodos de pago en el
futuro, sin que sea necesario rediseñar el funcionamiento central de
Caja.

## 5. Apertura de caja

Al iniciar una jornada de cobros, Administración o Dirección podrá
abrir la caja y registrar:

-   Fecha y hora de apertura.
-   Usuario responsable.
-   Saldo inicial de efectivo.

El saldo inicial representa el efectivo con el que comienza la jornada.
Debe quedar registrado para que el cierre pueda calcular el efectivo
esperado.

## 6. Movimientos durante la jornada

Los pagos en efectivo registrados durante una caja abierta se consideran
entradas de efectivo para esa jornada.

Los pagos por transferencia también forman parte del historial de pagos
de Deseret Edu, pero se contabilizan por separado y no se suman al
efectivo físico de la caja.

Cada movimiento debe conservar, como mínimo:

-   Identificador del movimiento.
-   Tipo de movimiento.
-   Importe.
-   Fecha y hora.
-   Usuario que lo registró.
-   Referencia al pago correspondiente, cuando aplique.
-   Observaciones, cuando sean necesarias.

Los movimientos deben conservar su relación con los pagos y los cargos
del alumno. Caja no debe reemplazar el historial de pagos ni la
distribución de los pagos entre cargos.

## 7. Cierre de caja

Al finalizar la jornada, Administración o Dirección podrá realizar el
cierre.

El sistema debe presentar:

-   Saldo inicial.
-   Total de pagos en efectivo registrados durante la jornada.
-   Total de efectivo esperado.
-   Importe de efectivo contado por el usuario que realiza el cierre.
-   Diferencia entre efectivo esperado y efectivo contado.
-   Fecha y hora del cierre.
-   Usuario responsable del cierre.
-   Observaciones sobre diferencias, si existen.

**Cálculo del efectivo esperado:**

`Efectivo esperado = Saldo inicial + Entradas en efectivo - Salidas de efectivo autorizadas`

En la primera versión, si no se habilitan salidas de efectivo desde
Caja, el cálculo se reduce a:

`Efectivo esperado = Saldo inicial + Total de pagos en efectivo`

Las transferencias bancarias no forman parte de este cálculo.

El cierre debe conservar tanto el importe esperado como el importe
contado. Una diferencia no debe corregirse alterando o eliminando los
pagos originales.

## 8. Historial y auditoría

El sistema debe conservar el historial de:

-   Aperturas de caja.
-   Cierres de caja.
-   Movimientos registrados.
-   Diferencias detectadas.
-   Ajustes o anulaciones que se autoricen en el futuro.

Las operaciones relevantes deben identificar al usuario responsable y su
fecha y hora. Las correcciones no deben borrar la información original;
deben quedar registradas mediante un mecanismo de auditoría.

Dirección podrá consultar los movimientos y cierres para supervisar la
operación, además de contar con los permisos operativos de
Administración.

## 9. Relación con Cobros y recibos

Caja forma parte del módulo financiero, pero debe mantenerse
diferenciada de la lógica de cargos y pagos:

-   **Cargo:** obligación económica del alumno, como inscripción o
    mensualidad.
-   **Pago:** dinero recibido del responsable del alumno o de una
    institución patrocinadora.
-   **Aplicación del pago:** distribución del importe recibido entre uno
    o varios cargos.
-   **Movimiento de caja:** registro del efecto de un pago en el
    efectivo físico de la caja, cuando el método sea efectivo.

Los pagos registrados en Deseret Edu generarán un recibo interno como
constancia. El recibo y el pago deben conservar una relación
identificable.

La futura integración con Factura Electrónica en Línea (FEL) de la SAT
de Guatemala deberá diseñarse como una capacidad separada. El recibo
interno no debe presentarse como documento tributario electrónico ni
confundirse con una factura certificada.

## 10. Decisiones y límites de la primera versión

  -----------------------------------------------------------------------
  Tema                                Decisión
  ----------------------------------- -----------------------------------
  Número de cajas                     Una caja institucional

  Responsable operativo               Administración; Dirección cuenta
                                      con los mismos permisos operativos

  Supervisión                         Dirección puede consultar
                                      movimientos, cierres y diferencias

  Apertura                            Por jornada

  Cierre                              Por jornada

  Saldo inicial                       Se registra al abrir

  Efectivo                            Afecta el efectivo esperado

  Transferencias                      Se registran separadamente; no
                                      afectan el efectivo físico

  Trazabilidad                        Cada operación identifica usuario,
                                      fecha y hora

  Múltiples cajeros o turnos          Fuera del alcance inicial

  Múltiples sucursales                Fuera del alcance inicial

  Recibos                             Recibo interno generado por el
                                      sistema

  FEL                                 Integración futura, contemplada en
                                      el diseño
  -----------------------------------------------------------------------

## 11. Consideraciones para el diseño técnico

Al implementar los modelos y procesos:

1.  El registro de pagos debe ser la fuente de información sobre el
    dinero recibido; Caja debe reflejar únicamente los movimientos que
    afectan el efectivo físico.
2.  No se deben sumar transferencias al saldo de efectivo.
3.  Un cierre debe conservar una fotografía de los totales calculados y
    del efectivo contado.
4.  Los pagos y movimientos confirmados no deben eliminarse físicamente
    para corregir errores.
5.  Las anulaciones y ajustes deberán tener autorización y auditoría.
6.  El sistema debe impedir que un mismo pago en efectivo se contabilice
    dos veces en Caja.
7.  La estructura debe ser sencilla para la operación actual, pero
    permitir incorporar otros métodos de pago o controles
    posteriormente.

------------------------------------------------------------------------

**Nota:** Este documento recoge las decisiones acordadas para el alcance
inicial del módulo de Caja. Los detalles operativos que todavía no se
han definido deberán validarse antes de implementar las reglas
correspondientes.
