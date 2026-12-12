#!/bin/bash
set -e

mkdir -p /run/mysqld
chown -R mysql:mysql /run/mysqld /var/lib/mysql

if command -v mariadbd >/dev/null 2>&1; then
  DBBIN=mariadbd
else
  DBBIN=mysqld
fi

$DBBIN --user=mysql --datadir=/var/lib/mysql --socket=/run/mysqld/mysqld.sock --pid-file=/run/mysqld/mysqld.pid --bind-address=127.0.0.1 &
MYSQL_PID=$!

for i in $(seq 1 30); do
  if command -v mariadb-admin >/dev/null 2>&1; then
    mariadb-admin ping --socket=/run/mysqld/mysqld.sock --silent 2>/dev/null && break
  else
    mysqladmin ping --socket=/run/mysqld/mysqld.sock --silent 2>/dev/null && break
  fi
  sleep 1
done

# Ensure schema exists (idempotent)
if command -v mariadb >/dev/null 2>&1; then
  mariadb --socket=/run/mysqld/mysqld.sock < /docker-entrypoint-initdb.d/init.sql || true
else
  mysql --socket=/run/mysqld/mysqld.sock < /docker-entrypoint-initdb.d/init.sql || true
fi

echo "MariaDB is ready. Starting Apache..."
exec apache2-foreground