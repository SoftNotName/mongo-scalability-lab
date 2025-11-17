# 🚀 Práctica: Simulación de Sistema Escalable con Docker, MongoDB y Nginx
**Sistemas Distribuidos – Escalabilidad**

Este proyecto simula una infraestructura escalable usando Docker, MongoDB (3 nodos) y un balanceador de carga con Nginx. El objetivo es analizar el comportamiento del sistema ante distintas cargas y observar el rendimiento al incrementar solicitudes.

---

## 📌 Objetivos
- Configurar una topología con 3 nodos MongoDB en contenedores Docker.
- Implementar un balanceador de carga con Nginx.
- Desplegar una aplicación web Flask que interactúe con los nodos.
- Ejecutar pruebas de carga para evaluar escalabilidad.
- Entorno reproducible mediante `docker-compose`.

---

## 📁 Estructura del repositorio
```
mongo-scalability-lab/
│
├── README.md
│
├── docker/
│   ├── docker-compose.yml
│   └── nginx/
│       └── nginx.conf
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
└── scripts/
    └── load_test.py
```

---

## 🔧 Requisitos previos
Asegúrate de tener instalado:
- Docker (https://www.docker.com/)
- Docker Compose (incluido en Docker Desktop)
- Python 3.10+
- pip

Verificar:
```bash
docker --version
docker-compose --version
python --version
```

---

## 🚀 Despliegue (local)
1. Clonar el repositorio:
```bash
git clone https://github.com/TU-USUARIO/mongo-scalability-lab
cd mongo-scalability-lab
```
2. Levantar la arquitectura:
```bash
docker-compose -f docker/docker-compose.yml up -d
```
3. Ver contenedores activos:
```bash
docker ps
```
Deberías ver contenedores como: `mongo1`, `mongo2`, `mongo3`, `webapp`, `nginx-lb` (nombres según docker-compose).

---

## 🌐 Servicios y puertos (ejemplo)
- Aplicación Flask: http://localhost:5000
- Balanceador Nginx: http://localhost (puerto 80)
- MongoDB nodo 1: 27017
- MongoDB nodo 2: 27018
- MongoDB nodo 3: 27019

---

## 🧪 Probar la aplicación
Verificar endpoint de estado:
```bash
curl http://localhost:5000/status
```
Respuesta esperada (ejemplo JSON):
```json
{ "status": "OK", "db": "Conectado" }
```

---

## ⚡ Prueba de carga
Un script de ejemplo que envía múltiples solicitudes al balanceador:
```bash
python scripts/load_test.py
```
Ajusta el número de solicitudes en el script según necesites para experimentar con la carga.

---

## 🔍 Comprobaciones y troubleshooting
- Ver logs de cada nodo:
```bash
docker logs mongo1
docker logs mongo2
docker logs mongo3
```
- Reiniciar servicios:
```bash
docker-compose -f docker/docker-compose.yml restart
```
- Apagar toda la infraestructura:
```bash
docker-compose -f docker/docker-compose.yml down
```

---

## 🧱 Descripción breve de archivos clave
- `docker/docker-compose.yml` — crea los 3 nodos MongoDB, la aplicación Flask y el balanceador Nginx; define la red `mongo-cluster`.
- `docker/nginx/nginx.conf` — configuración de Nginx para balanceo/redirección al servicio Flask.
- `app/app.py` — aplicación Flask que se conecta a los nodos MongoDB; incluye `/status`.
- `scripts/load_test.py` — script para enviar solicitudes y medir comportamiento bajo carga.

---

## 🧠 Análisis esperado (para el informe)
- Observa cómo responden los nodos bajo presión.
- Si la latencia incrementa con más solicitudes.
- Mejoras (o no) al tener múltiples instancias de MongoDB y un LB.
- Rol del balanceador Nginx en la distribución de carga.
- Impacto de conectar a múltiples nodos vs un solo nodo.

---

## ✔️ Criterios de evaluación (sugeridos)
- Funcionamiento (40%): Infraestructura corre sin errores.
- Escalabilidad (30%): Balanceo y comportamiento bajo carga.
- Documentación (20%): README claro y reproducible.
- Creatividad (10%): mejoras o experimentos adicionales.

---

## 📚 Referencias
- Docker Docs: https://docs.docker.com/compose/
- MongoDB Docs: https://www.mongodb.com/docs/
- Nginx Load Balancing: https://nginx.org/en/docs/http/load_balancing.html

---