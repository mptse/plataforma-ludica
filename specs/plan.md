# Plan tecnico

## Modelo de datos

```mermaid
erDiagram
    CLASE ||--o{ NINO : tiene
    ACTIVIDAD ||--o{ PREGUNTA : contiene
    NINO ||--o{ INTENTO : realiza
    ACTIVIDAD ||--o{ INTENTO : recibe

    CLASE {
        int id PK
        text nombre
        text codigo
    }

    NINO {
        int id PK
        text alias
        text avatar
        int clase_id FK
    }

    ACTIVIDAD {
        int id PK
        text titulo
        text descripcion
        int orden
    }

    PREGUNTA {
        int id PK
        text enunciado
        json opciones
        text respuesta_correcta
        int actividad_id FK
    }

    INTENTO {
        int id PK
        int nino_id FK
        int actividad_id FK
        int aciertos
        int total
        int duracion_segundos
        datetime fecha
    }
```
