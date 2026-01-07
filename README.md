
## Tecnologías utilizadas

- Backend: FastAPI (Python)
- Frontend: React + Vite
- Procesamiento de texto: NLTK, scikit-learn
- Contenedorización: Docker y Docker Compose

---

## Colección documental

La colección documental utilizada procede del volcado oficial de Wikipedia en español, cuyo tamaño descomprimido supera los 20 GB.

Debido a limitaciones de hardware, para la indexación y las pruebas se ha utilizado una muestra representativa del corpus completo en formato texto plano.

El corpus completo no se incluye en el repositorio debido a su gran tamaño.

---

## Estructura del proyecto

backend/
frontend/
docker-compose.yml
README.md

## Instalación y ejecución

### Requisitos

- Docker y Docker Compose
- Node.js y npm (para el frontend)

---

### Backend

Desde la raíz del proyecto, ejecutar:

bash
docker-compose up --build
El backend estará disponible en:

http://localhost:8050

### Indexación de documentos

Una vez levantado el backend, acceder a:

http://localhost:8050/docs


Ejecutar el endpoint:

POST /index

### Frontend

Acceder a la carpeta del frontend y ejecutar:

npm install
npm run dev


El frontend estará disponible en:

http://localhost:5173

### Uso del sistema

Ejecutar el indexado de documentos.

Introducir una consulta en el frontend.

El sistema devuelve los documentos más relevantes junto con su puntuación.

