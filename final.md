graph TD
    A[Entrega] --> B[Carpeta del proyecto Django]
    A --> C[Archivo README.md]

    style A fill:#bbf,stroke:#333,stroke-width:2px,font-weight:bold
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#bbf,stroke:#333,stroke-width:2px
    B -- "sin la carpeta venv/" --> D[Instrucción de exclusión]
    C -- "con instrucciones para ejecutar" --> E[Instrucción de inclusión]
