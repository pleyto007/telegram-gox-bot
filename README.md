# ⚡ DODOX OFFICIAL BOT

Bienvenido al repositorio del DODOX Official Bot integrable con Telegram. Esta estructura está diseñada para escalar y crecer, soportando academia, economía (DOX), misiones, referidos, CTFs, soporte y un panel de administración.

---

## Estructura del proyecto

```
telegram-gox-bot/
│
├── bot/                          # Lógica del bot Telegram
│   ├── main.py                   # Punto de arranque del bot
│   ├── config.py                 # Configuración y variables de entorno
│   ├── handlers/                 # Funcionalidades principales
│   ├── keyboards/                # Botones y menús
│   ├── utils/                    # Utilidades diversas
│   └── middleware/               # Logging, traducción, etc
├── admin_panel/                  # Panel web del admin (FastAPI)
├── migrations/                   # Migraciones de BD
├── requirements.txt              # Dependencias
└── docker-compose.yml            # Orquestación
```

---

## Features principales

- Multilenguaje (es/en/pt)
- Academia
  - Mentoría
  - Cursos
  - Laboratorios
  - CTF
- Ganar DOX
  - Referidos
  - Misiones
  - Ranking
  - Comprar DOX
- Perfil
  - Billetera
  - Usuario
  - Estadísticas
- Comunidad
  - Chat, colaboraciones, anuncios
- Configuración & Soporte
- Panel de administración web

---

## Setup básico
1. Copia `.env.example` a `.env` y pon tus credenciales
2. `pip install -r requirements.txt`
3. Ejecuta el bot (`python bot/main.py`)
4. Ejecuta el admin panel (`python admin_panel/app.py`)


---

## ¿Cómo contribuir?
Crea ramas a partir de `dodox-official`, haz tu PR.
