#!/bin/sh
set -e

echo "Aguardando Postgres..."
until alembic current 2>/dev/null; do
  echo "Postgres indisponível - aguardando..."
  sleep 2
done

echo "Postgres disponível! Executando migrações..."
alembic upgrade head

echo "Migrações concluídas!"

echo "Populando dados iniciais..."

python -m seeders.run
echo "Dados iniciais populados!"

echo "Iniciando aplicação..."
exec uvicorn app.main:app --host 0.0.0.0 --port 9999