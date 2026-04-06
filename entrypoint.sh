# Di terminal Windows (bukan di container)
# Buat file baru
echo. > entrypoint.sh

#!/bin/sh

# Menunggu database siap
echo "Waiting for database to be ready..."
sleep 5

# Menjalankan migrasi database
echo "Running database migrations..."
alembic upgrade head

# Menjalankan aplikasi FastAPI
echo "Starting FastAPI application..."
exec uvicorn main:app --host 0.0.0.0 --port 8000 --reload