# Arquitectura de Purple Team Scenario Mapper

## Contexto

Gestión de escenarios Purple Team, evidencias, cobertura MITRE ATT&CK y acciones de mejora.

## Diseño inicial

La solución se organizará en dominio (`src/`), puntos de integración (`api/`),
presentación opcional (`frontend/`), configuración, pruebas y documentación.
Los datos de muestra se separan entre `data/sample/` y `data/synthetic/`.

No se ha elegido aún framework web, base de datos ni proveedor externo. Las
decisiones se registrarán como ADR antes de introducir infraestructura.

## Límites

El proyecto no dependerá implícitamente de otros proyectos del portafolio. Los
componentes realmente reutilizables podrán evolucionar en `shared/` con
versionado y contrato explícito.
